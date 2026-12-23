import { useEffect, useId, useMemo, useRef, type FormEvent } from "react";
import { useLocation } from "react-router-dom";
import { useDispatch, useSelector } from "react-redux";
import { services } from "@shared/content/siteContent";
import { contactStatus } from "@shared/content/contactStatus";
import { DynamicModuleLoader, type DynamicReducersList } from "@shared/lib/components";
import { emitSafeEvent } from "@shared/lib/analytics";
import { deliverEnquiry, getLeadConfiguration, type LeadPayload } from "@shared/lib/leads";
import { AppButton, AppLink, AppText, Arrow } from "@shared/ui";
import { enquiryFormActions, enquiryFormReducer, selectEnquiryForm, validateEnquiryForm, type EnquiryFormValues } from "./model";
import styles from "./EnquiryForm.module.scss";

const reducers: DynamicReducersList = { enquiryForm: enquiryFormReducer };
const EnquiryFormContent = ({ initialService = "" }: { initialService?: string }) => {
    const formId = useId();
    const formRef = useRef<HTMLFormElement>(null);
    const location = useLocation();
    const dispatch = useDispatch();
    const { values, errors, status, message, started } = useSelector(selectEnquiryForm);
    const pendingRef = useRef(false);
    const mountedRef = useRef(false);
    const controllerRef = useRef<AbortController | null>(null);
    const attemptRef = useRef<{ key: string; payload: LeadPayload } | null>(null);
    const { endpoint, enabled, localDevelopment } = getLeadConfiguration(import.meta.env);
    const queryService = new URLSearchParams(location.search).get("service") ?? "";
    const requestedService = services.some((service) => service.slug === (initialService || queryService)) ? (initialService || queryService) : "";
    const selectOptions = useMemo(() => services.map((service) => ({ value: service.slug, label: service.title })), []);
    const selectedService = !started && !values.service ? requestedService : values.service;
    const locked = status === "pending" || status === "success";

    useEffect(() => {
        mountedRef.current = true;
        return () => { mountedRef.current = false; controllerRef.current?.abort(); };
    }, []);

    useEffect(() => {
        if (requestedService) dispatch(enquiryFormActions.initializeService(requestedService));
    }, [dispatch, requestedService]);

    const update = (field: keyof EnquiryFormValues, value: string) => {
        if (pendingRef.current || status === "success") return;
        attemptRef.current = null;
        dispatch(enquiryFormActions.setField({ field, value }));
        dispatch(enquiryFormActions.setStatus("idle"));
        dispatch(enquiryFormActions.setMessage(""));
        if (!started) {
            dispatch(enquiryFormActions.markStarted());
            emitSafeEvent("form_start", { page: location.pathname });
        }
    };

    const submit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();
        if (pendingRef.current || status === "success") return;
        const submitted = { ...values, service: selectedService };
        const nextErrors = validateEnquiryForm(submitted);
        dispatch(enquiryFormActions.setErrors(nextErrors));
        if (Object.keys(nextErrors).length > 0) {
            dispatch(enquiryFormActions.setStatus("error"));
            dispatch(enquiryFormActions.setMessage("Проверьте выделенные поля. Данные сохранены в форме."));
            requestAnimationFrame(() => formRef.current?.querySelector<HTMLElement>('[aria-invalid="true"]')?.focus());
            emitSafeEvent("form_error", { reason: "validation", page: location.pathname });
            return;
        }
        if (!enabled || !endpoint) {
            dispatch(enquiryFormActions.setStatus("error"));
            dispatch(enquiryFormActions.setMessage(contactStatus.message));
            emitSafeEvent("form_error", { reason: "endpoint_unavailable", page: location.pathname });
            return;
        }
        if (!attemptRef.current) {
            const params = new URLSearchParams(location.search);
            attemptRef.current = {
                key: crypto.randomUUID(),
                payload: {
                    name: submitted.name.trim(), contact: submitted.contact.trim(), service: submitted.service,
                    task: submitted.task.trim(), page: location.pathname, submittedAt: new Date().toISOString(),
                    utm: { source: params.get("utm_source"), medium: params.get("utm_medium"), campaign: params.get("utm_campaign") },
                },
            };
        }
        pendingRef.current = true;
        controllerRef.current = new AbortController();
        dispatch(enquiryFormActions.setStatus("pending"));
        dispatch(enquiryFormActions.setMessage("Отправляем задачу…"));
        try {
            await deliverEnquiry(endpoint, attemptRef.current.payload, attemptRef.current.key, fetch, controllerRef.current.signal, { origin: window.location.origin, development: localDevelopment });
            if (!mountedRef.current) return;
            dispatch(enquiryFormActions.setStatus("success"));
            dispatch(enquiryFormActions.setMessage("Спасибо! Обращение принято. Свяжемся с вами по указанному контакту."));
            emitSafeEvent("form_success", { service: submitted.service, page: location.pathname });
        } catch {
            if (!mountedRef.current) return;
            pendingRef.current = false;
            dispatch(enquiryFormActions.setStatus("error"));
            dispatch(enquiryFormActions.setMessage("Не удалось отправить обращение. Данные остались в форме — повторите отправку или напишите нам на почту."));
            emitSafeEvent("form_error", { reason: "delivery", page: location.pathname });
        }
    };

    return (
        <div id="contact" className={styles.layout} data-contact-method="form">
            <div>
                <AppText className={styles.eyebrow} size="xs" weight="bold">Начнём с вашей задачи</AppText>
                <AppText className={styles.introTitle} as="h2" size="xl" weight="medium">Расскажите, что хотите изменить</AppText>
                <AppText className={styles.introText}>Заполните форму: опишите задачу и оставьте удобный контакт. Можно также связаться с нами по почте или в Telegram.</AppText>
                <AppLink className={styles.email} to={contactStatus.emailHref}>Почта: {contactStatus.email} ↗</AppLink>
                <div id={`${formId}-delivery`} className={styles.note}>{enabled ? (localDevelopment ? "Локальный режим: отправка через API разработчика. Для проверки используйте тестовые данные." : "Опишите задачу, оставьте контакт и отправьте обращение. Подтверждение появится здесь.") : contactStatus.message}</div>
                <AppText><AppLink className={styles.email} to={contactStatus.telegramHref}>Telegram: {contactStatus.telegram} ↗</AppLink></AppText>
            </div>
            <form ref={formRef} className={styles.form} onSubmit={submit} noValidate aria-describedby={`${formId}-delivery ${formId}-status`} aria-busy={status === "pending"}>
                <div className={styles.pair}>
                    <label htmlFor={`${formId}-name`}>Как к вам обращаться<input id={`${formId}-name`} value={values.name} onChange={(event) => update("name", event.target.value)} required readOnly={locked} maxLength={100} aria-invalid={Boolean(errors.name)} aria-describedby={errors.name ? `${formId}-name-error` : undefined} autoComplete="name" placeholder="Ваше имя" />{errors.name && <small id={`${formId}-name-error`}>{errors.name}</small>}</label>
                    <label htmlFor={`${formId}-contact`}>Один удобный контакт<input id={`${formId}-contact`} value={values.contact} onChange={(event) => update("contact", event.target.value)} required readOnly={locked} maxLength={200} aria-invalid={Boolean(errors.contact)} aria-describedby={errors.contact ? `${formId}-contact-error` : undefined} placeholder="Email, телефон или @username" autoComplete="email" />{errors.contact && <small id={`${formId}-contact-error`}>{errors.contact}</small>}</label>
                </div>
                <label htmlFor={`${formId}-service`}>Услуга (необязательно)<select id={`${formId}-service`} value={selectedService} onChange={(event) => update("service", event.target.value)} disabled={locked} aria-invalid={Boolean(errors.service)} aria-describedby={errors.service ? `${formId}-service-error` : undefined}><option value="">Нужна консультация</option>{selectOptions.map((option) => <option key={option.value} value={option.value}>{option.label}</option>)}</select>{errors.service && <small id={`${formId}-service-error`}>{errors.service}</small>}</label>
                <label htmlFor={`${formId}-task`}>Что нужно сделать<textarea id={`${formId}-task`} rows={5} value={values.task} onChange={(event) => update("task", event.target.value)} required readOnly={locked} maxLength={4000} aria-invalid={Boolean(errors.task)} aria-describedby={errors.task ? `${formId}-task-error` : undefined} placeholder="Контекст, задача и ожидаемый результат" />{errors.task && <small id={`${formId}-task-error`}>{errors.task}</small>}</label>
                <div id={`${formId}-status`} className={`${styles.status} ${status === "success" ? styles.success : ""}`} role="status" aria-live="polite">{message}</div>
                <AppButton type="submit" loading={status === "pending"} disabled={locked || !enabled} addonRight={<Arrow />}>{status === "success" ? "Обращение принято" : "Отправить задачу"}</AppButton>
                <AppText className={styles.consent}>{enabled ? "Порядок обработки данных и условия обращения указаны " : "Об обращениях и данных — "}<AppLink to="/privacy">на правовой странице</AppLink>.</AppText>
            </form>
        </div>
    );
};

export const EnquiryForm = (props: { initialService?: string }) => (
    <DynamicModuleLoader reducers={reducers}><EnquiryFormContent {...props} /></DynamicModuleLoader>
);