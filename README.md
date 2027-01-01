# NezhaIcons

Library ikon 3D vektor buatan sendiri gaya tile glossy: squircle bevel tebal, gradient vertikal harmonis per kategori, gloss, rim-light, objek utama berwarna detail di plate porcelain (seperti muka jam putih di tile biru), badge semantik kecil, bayangan kontak, transparan. Versi 0.4.0. **272 ikon unik** (glyph dan pasangan warna berbeda semua, terverifikasi tes) dalam kategori absensi, alam, bisnis, kesehatan, keuangan, makanan, media, olahraga, pendidikan, sosial, teknologi, transportasi, ui. Target jangka panjang 1000 ikon.

## Install (npm)
```bash
npm install @nezhavalkyriesoft/nezha-icons
npm install @nezhavalkyriesoft/nezha-icons-react
npm install @nezhavalkyriesoft/nezha-icons-vue
npm install @nezhavalkyriesoft/nezha-icons-svelte
```
## React
```tsx
import { NezhaIcon } from '@nezhavalkyriesoft/nezha-icons-react';
<NezhaIcon name="attendance-check" size={48} />
```
## Vue
```vue
<script setup>import { NezhaIcon } from '@nezhavalkyriesoft/nezha-icons-vue';</script>
<template><NezhaIcon name="attendance-check" :size="48" /></template>
```
## Svelte
```svelte
<script>import { NezhaIcon } from '@nezhavalkyriesoft/nezha-icons-svelte';</script>
<NezhaIcon name="attendance-check" size={48} />
```
## Core / SVG string
```ts
import { iconSvg, icons } from '@nezhavalkyriesoft/nezha-icons';
const svg = iconSvg('attendance-check', 48);
```
## Android
Vector drawable `R.drawable.ic_nezha_attendance_check`, daftar nama di `NezhaIcons.names`.
## iOS
Swift Package `NezhaIcons`, `NezhaIcons.svgURL("attendance-check")`.

## Galeri
`npm run gallery` lalu buka http://localhost:4173

## Lisensi
MIT. Ikon adalah karya vektor original Nezha Valkyrie Soft.
