from fastapi import FastAPI

app = FastAPI(
    title="SUPDECO Cloud Native API",
    description="Projet CI/CD et déploiement Kubernetes",
    version="1.0.0"
)

@app.get("/")
def accueil():
    return {
        "message": "Application FastAPI déployée avec succès",
        "prenom": "Baye Cheikh",
        "nom": "Ndiaye",
        "version": "1.0.0"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
