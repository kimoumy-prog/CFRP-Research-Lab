import {defineConfig} from 'vite'
import react from '@vitejs/plugin-react'
import tailwind from '@tailwindcss/vite'
export default defineConfig(({mode})=>({
 base:'./',publicDir:mode==='demo'?'demo-data':false,build:{outDir:mode==='demo'?'pages':'dist'},
 plugins:[react(),tailwind()],server:{proxy:{'/api':'http://127.0.0.1:8741'}}
}))