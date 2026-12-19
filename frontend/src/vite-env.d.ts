/// <reference types="vite/client" />

declare module "*.module.scss" {
    const classes: Record<string, string>;
    export = classes;
}

interface ImportMetaEnv {
    readonly VITE_LEAD_ENDPOINT?: string;
    readonly VITE_LEAD_ENABLED?: string;
    readonly VITE_PRIVACY_APPROVED?: string;
}

interface ImportMeta {
    readonly env: ImportMetaEnv;
}
