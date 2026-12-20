import { createSlice, type PayloadAction } from "@reduxjs/toolkit";
import { services } from "../../../shared/content/siteContent.ts";
import type { EnquiryFormErrors, EnquiryFormSchema, EnquiryFormStatus, EnquiryFormValues } from "./types";

export const initialEnquiryFormState: EnquiryFormSchema = {
    values: { name: "", contact: "", service: "", task: "" },
    errors: {},
    status: "idle",
    message: "",
    started: false,
};

const enquiryFormSlice = createSlice({
    name: "enquiryForm",
    initialState: initialEnquiryFormState,
    reducers: {
        setField: (state, action: PayloadAction<{ field: keyof EnquiryFormValues; value: string }>) => {
            const { field, value } = action.payload;
            state.values[field] = value;
            delete state.errors[field];
        },
        setErrors: (state, action: PayloadAction<EnquiryFormErrors>) => {
            state.errors = action.payload;
        },
        setStatus: (state, action: PayloadAction<EnquiryFormStatus>) => {
            state.status = action.payload;
        },
        setMessage: (state, action: PayloadAction<string>) => {
            state.message = action.payload;
        },
        markStarted: (state) => {
            state.started = true;
        },
        initializeService: (state, action: PayloadAction<string>) => {
            if (!state.values.service) state.values.service = action.payload;
        },
    },
});

export const { actions: enquiryFormActions, reducer: enquiryFormReducer } = enquiryFormSlice;

export const validateEnquiryForm = (values: EnquiryFormValues): EnquiryFormErrors => {
    const errors: EnquiryFormErrors = {};
    const name = values.name.trim();
    const contact = values.contact.trim();
    const task = values.task.trim();
    if (name.length < 2 || name.length > 100) errors.name = "Укажите имя от 2 до 100 символов.";
    const usableContact = /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(contact)
        || /^@[A-Za-z0-9_]{5,32}$/.test(contact)
        || (/^\+?[0-9 ()-]+$/.test(contact) && contact.replace(/\D/g, "").length >= 7 && contact.replace(/\D/g, "").length <= 15);
    if (!usableContact || contact.length > 200) errors.contact = "Укажите один контакт: email, телефон или @username.";
    if (values.service && !services.some((service) => service.slug === values.service)) errors.service = "Выберите услугу из списка или консультацию.";
    if (task.length < 20 || task.length > 4000) errors.task = "Опишите задачу: от 20 до 4000 символов.";
    return errors;
};
