// Firebase web config (public by design — access is enforced by firestore.rules)
export const firebaseConfig = {
  apiKey: "AIzaSyDIS-YdrsOxxsTN3e1Zb2_fHd2unxK594I",
  authDomain: "aatundu-family-tree.firebaseapp.com",
  projectId: "aatundu-family-tree",
  storageBucket: "aatundu-family-tree.firebasestorage.app",
  messagingSenderId: "760993153364",
  appId: "1:760993153364:web:c4a6cb6e0bd220facf48c1"
};

// Google Apps Script web app that stores photos privately in the admin's Google Drive.
// Set after deploying apps-script/Code.gs (Deploy > New deployment > Web app).
// Until then the app shows "Photo storage is being connected by the admin".
export const PHOTO_API = "";
