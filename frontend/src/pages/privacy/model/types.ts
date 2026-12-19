export interface PrivacySection { title: string; paragraphs: readonly string[]; items?: readonly string[]; }
export interface PrivacyPageModel { status: string; sections: readonly PrivacySection[]; }
