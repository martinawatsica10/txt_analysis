import * as esbuild from "esbuild";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const entry = path.join(__dirname, "txt_analysis/public/js/src/ta_desk_libs.entry.js");
const outfile = path.join(__dirname, "txt_analysis/public/js/bundles/ta_desk_libs.bundle.js");

async function main() {
	fs.mkdirSync(path.dirname(outfile), { recursive: true });
	await esbuild.build({
		absWorkingDir: __dirname,
		entryPoints: [entry],
		bundle: true,
		format: "iife",
		platform: "browser",
		legalComments: "none",
		minify: false,
		outfile,
		loader: { ".css": "empty" },
	});
}

main().catch((e) => {
	console.error(e);
	process.exit(1);
});
