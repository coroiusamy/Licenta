# Frontend - Medical Analyzer Mobile App

AplicaÈ›ie mobilÄƒ React Native pentru Medical Analyzer.

## íº€ Setup

### 1. InstaleazÄƒ dependenÈ›ele
```bash
cd frontend
npm install
```

### 2. InstaleazÄƒ dependenÈ›e suplimentare
```bash
npx expo install expo-camera expo-document-picker expo-file-system
npx expo install @react-navigation/native @react-navigation/stack
npx expo install react-native-screens react-native-safe-area-context
npm install axios
```

### 3. RuleazÄƒ aplicaÈ›ia

#### Development Build (Expo Go)
```bash
npm start
# sau
npx expo start
```

ScaneazÄƒ QR code cu Expo Go app (iOS/Android)

#### Production Build
```bash
# Android
npx expo build:android

# iOS
npx expo build:ios
```

## í³± FuncÈ›ionalitÄƒÈ›i

- í³¸ Scanare analize (camerÄƒ sau galerie)
- í³„ Upload PDF analize
- í³Š Vizualizare istoric analize
- í´– PredicÈ›ii AI pentru boli
- ï¿½ï¿½ Comparare preÈ›uri laboratore

## í¿— StructurÄƒ
```
frontend/
â”œâ”€â”€ App.js              # Entry point
â”œâ”€â”€ assets/             # Imagini, fonturi
â”œâ”€â”€ components/         # Componente refolosibile
â”œâ”€â”€ screens/            # Ecrane aplicaÈ›ie
â”œâ”€â”€ services/           # API calls
â””â”€â”€ utils/              # Helper functions
```

## í´§ Configurare Backend URL

EditeazÄƒ `services/api.js` È™i seteazÄƒ URL-ul backend-ului:
```javascript
const API_URL = 'http://192.168.1.100:8000'; // IP-ul PC-ului tÄƒu
```
