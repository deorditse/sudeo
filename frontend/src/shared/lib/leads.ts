export interface LeadPayload {
    name: string;
    contact: string;
    service: string;
    task: string;
    page: string;
    submittedAt: string;
    utm: { source: string | null; medium: string | null; campaign: string | null };
}

export interface LeadReceipt { id: string; }

interface LeadEnvironment {
    DEV?: boolean;
    VITE_LEAD_ENDPOINT?: string;
    VITE_LEAD_ENABLED?: string;
    VITE_PRIVACY_APPROVED?: string;
}

export const getLeadConfiguration = (env: LeadEnvironment) => {
    const endpoint = env.VITE_LEAD_ENDPOINT?.trim() || (env.DEV ? "/api/enquiries" : "");
    const localDevelopment = env.DEV === true && endpoint === "/api/enquiries";
    const approved = env.VITE_LEAD_ENABLED === "true" && env.VITE_PRIVACY_APPROVED === "true";
    return { endpoint, enabled: Boolean(endpoint && env.VITE_LEAD_ENABLED !== "false" && (localDevelopment || approved)), localDevelopment };
};

export const deliverEnquiry = async (
    endpoint: string,
    payload: LeadPayload,
    idempotencyKey: string,
    transport: typeof fetch = fetch,
    ownerSignal?: AbortSignal,
    context?: { origin: string; development: boolean },
): Promise<LeadReceipt> => {
    ownerSignal?.throwIfAborted();
    const url = new URL(endpoint, context?.origin);
    const sameOriginLoopback = context?.development === true && url.protocol === "http:"
        && url.origin === new URL(context.origin).origin
        && ["localhost", "127.0.0.1", "[::1]"].includes(url.hostname);
    if ((url.protocol !== "https:" && !sameOriginLoopback) || url.username || url.password || url.hash) {
        throw new Error("Lead endpoint must be credential-free HTTPS");
    }
    const response = await transport(url.href, {
        method: "POST",
        redirect: "error",
        credentials: "omit",
        signal: ownerSignal ? AbortSignal.any([ownerSignal, AbortSignal.timeout(15_000)]) : AbortSignal.timeout(15_000),
        headers: { "Content-Type": "application/json", "Idempotency-Key": idempotencyKey },
        body: JSON.stringify(payload),
    });
    if (!response.ok) throw new Error("Lead delivery rejected");
    const receipt: unknown = await response.json();
    if (!receipt || typeof receipt !== "object" || !("status" in receipt) || receipt.status !== "accepted"
        || !("durable" in receipt) || receipt.durable !== true || !("id" in receipt)
        || typeof receipt.id !== "string" || !receipt.id.trim()) {
        throw new Error("Lead delivery is not durably confirmed");
    }
    return { id: receipt.id };
};
