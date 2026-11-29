import type { CapacitorConfig } from '@capacitor/cli'

const config: CapacitorConfig = {
  appId: 'com.fojin.app',
  appName: '佛音',
  webDir: 'dist',
  // 原生请求（CapacitorHttp）不受 CORS 限制，APK 内无需代理
  android: {
    allowMixedContent: false,
  },
}

export default config
