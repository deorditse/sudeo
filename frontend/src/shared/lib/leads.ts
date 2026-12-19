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

export const deliverEnquiry = async (
    endpoint: string,
    payload: LeadPayload,
    idempotencyKey: string,
    transport: typeof fetch = fetch,
    ownerSignal?: AbortSignal,
): Promise<LeadReceipt> => {
    ownerSignal?.throwIfAborted();
    const url = new URL(endpoint);
    if (url.protocol !== "https:" || url.username || url.password || url.hash) {
        throw new Error("Lead endpoint must be credential-free HTTPS");
    }
    const response = await transport(endpoint, {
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
