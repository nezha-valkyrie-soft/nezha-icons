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

## Fastest path (one-time, ~3 minutes)
1. Create a free npm account at https://www.npmjs.com/signup and create the free organization/scope `nezha` at https://www.npmjs.com/org/create (name must be `nezha` for `@nezha/*`).
2. In npm: Access Tokens -> Generate New Token -> Granular Access Token with read/write for `@nezha` packages.
3. In GitHub repo nezha-valkyrie-soft/nezha-icons: Settings -> Secrets and variables -> Actions -> add secret `NPM_TOKEN` with that token (never paste it in chat).
4. Actions tab -> "Publish to npm" -> Run workflow. All four packages publish; verify with `npm view @nezha/icons version` and `npm install @nezha/icons-react`.
