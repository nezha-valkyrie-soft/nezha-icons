# Publishing NezhaIcons to npm

Packages (names checked available on npm registry 2027-01-01, not yet published):
- `@nezha/icons` (core)
- `@nezha/icons-react`
- `@nezha/icons-vue`
- `@nezha/icons-svelte`

Requires an npm account owning the `@nezha` scope/org, or rename scope in `tools/generate.py` + `tools/prepare-npm.mjs`.

```bash
npm login
npm install
python3 tools/generate.py && node tools/prepare-npm.mjs && node tools/test.mjs
for d in core react vue svelte; do (cd packages/$d && npm run build && npm publish --access public); done
```

Never paste an npm token in chat. Use `npm login` or a granular access token stored in CI secrets / Secure Vault.
