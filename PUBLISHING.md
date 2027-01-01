# Publishing NezhaIcons to npm

Packages (scope @nezhavalkyriesoft, npm organization owned by skidev):
- `@nezhavalkyriesoft/nezha-icons` (core)
- `@nezhavalkyriesoft/nezha-icons-react`
- `@nezhavalkyriesoft/nezha-icons-vue`
- `@nezhavalkyriesoft/nezha-icons-svelte`

The `@nezhavalkyriesoft` npm organization already exists (owner: skidev). Publishing uses the `NPM_TOKEN` GitHub Actions secret only; never paste a token in chat.

```bash
npm login
npm install
python3 tools/generate.py && node tools/prepare-npm.mjs && node tools/test.mjs
for d in core react vue svelte; do (cd packages/$d && npm run build && npm publish --access public); done
```

Never paste an npm token in chat. Use `npm login` or a granular access token stored in CI secrets / Secure Vault.

## Fastest path (one-time, ~3 minutes)
1. Sign in to npm as skidev (owner of the free organization `@nezhavalkyriesoft`).
2. In npm: Access Tokens -> Generate New Token -> Granular Access Token with read/write for `@nezhavalkyriesoft` packages.
3. In GitHub repo nezha-valkyrie-soft/nezha-icons: Settings -> Secrets and variables -> Actions -> add secret `NPM_TOKEN` with that token (never paste it in chat).
4. Actions tab -> "Publish to npm" -> Run workflow. All four packages publish; verify with `npm view @nezhavalkyriesoft/nezha-icons version` and `npm install @nezhavalkyriesoft/nezha-icons-react`.
