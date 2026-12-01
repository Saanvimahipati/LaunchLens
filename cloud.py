"""Optional Firebase identity and persistence; configured only by project owner."""
import os

def enabled(): return bool(os.getenv('FIREBASE_PROJECT_ID'))
def app():
 import firebase_admin
 if not firebase_admin._apps: firebase_admin.initialize_app(options={'projectId':os.environ['FIREBASE_PROJECT_ID']})
 return firebase_admin.get_app()
def identity(token):
 from firebase_admin import auth
 return auth.verify_id_token(token,app=app(),check_revoked=True)['uid']
def collection(uid):
 from firebase_admin import firestore
 return firestore.client(app=app()).collection('users').document(uid).collection('records')
def save(uid,kind,payload):
 from firebase_admin import firestore
 collection(uid).add({'kind':kind,'payload':payload,'created':firestore.SERVER_TIMESTAMP})
def records(uid):
 return [{'kind':d['kind'],**d['payload']} for s in collection(uid).order_by('created',direction='DESCENDING').stream() for d in [s.to_dict()]]
