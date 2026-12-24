export const getExternalLinkProps = (to: string, rel = "") => {
    if (!/^(?:https?:)?\/\//i.test(to)) return {};
    const tokens = rel.split(/\s+/).filter((token) => token && token.toLowerCase() !== "opener");
    return { target: "_blank", rel: [...new Set([...tokens, "noopener", "noreferrer"])].join(" ") };
};
