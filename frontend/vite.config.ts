import path from "path";
import { readFile } from "node:fs/promises";
import react from "@vitejs/plugin-react";
import { defineConfig, type Plugin } from "vite";
import { routeManifest } from "./src/shared/config/routes";

const prerenderedPreview: Plugin = {
    name: "sudeo-prerendered-preview",
    async configurePreviewServer(server) {
        const paths = new Set(routeManifest.map((route) => route.path));
        const notFound = await readFile(path.resolve(server.config.root, server.config.build.outDir, "404.html"));
        server.middlewares.use((request, response, next) => {
            let url: URL;
            try { url = new URL(request.url ?? "/", "http://127.0.0.1"); }
            catch { response.statusCode = 400; response.end("Invalid request URL"); return; }
            if (url.pathname !== "/" && paths.has(url.pathname)) {
                response.writeHead(308, { Location: `${url.pathname}/${url.search}` });
                response.end();
                return;
            }
            const normalized = url.pathname.replace(/\/+$/, "") || "/";
            if (!paths.has(normalized) && !path.extname(url.pathname) && url.pathname !== "/CNAME") {
                response.writeHead(404, { "Content-Type": "text/html; charset=utf-8" });
                response.end(notFound);
                return;
            }
            next();
        });
    },
};

export default defineConfig({
    plugins: [react(), prerenderedPreview],
    resolve: {
        alias: [
            { find: "@app", replacement: path.resolve(__dirname, "src/app") },
            { find: "@pages", replacement: path.resolve(__dirname, "src/pages") },
            { find: "@widgets", replacement: path.resolve(__dirname, "src/widgets") },
            { find: "@shared", replacement: path.resolve(__dirname, "src/shared") },
            { find: "@", replacement: path.resolve(__dirname, "src") },
        ],
    },
    css: {
        modules: {
            exportGlobals: false,
        },
    },
    build: {
        assetsInlineLimit: 0,
        cssCodeSplit: false,
        manifest: true,
        minify: "terser",
        outDir: "docs",
        emptyOutDir: false,
        terserOptions: {
            compress: {
                passes: 3,
            },
            mangle: true,
        },
    },
});
