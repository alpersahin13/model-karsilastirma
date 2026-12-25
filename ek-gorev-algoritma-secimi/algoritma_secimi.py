"""3 problemde iki algoritmayı karşılaştırır. Veri setleri scikit-learn ile hazır geliyor."""

from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.datasets import load_breast_cancer, load_diabetes, load_wine
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def siniflandirma():
    """Tümör iyi huylu mu, kötü huylu mu?"""
    X, y = load_breast_cancer(return_X_y=True)
    modeller = {
        "Lojistik regresyon": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "Karar ağacı": DecisionTreeClassifier(random_state=42),
    }
    print("1) Sınıflandırma, metrik: F1 (1'e yakın olan iyi)")
    for ad, model in modeller.items():
        # Veri 5 parçaya bölünür, her seferinde biri test olur
        puanlar = cross_val_score(model, X, y, cv=5, scoring="f1_macro")
        print(f"   {ad}: {puanlar.mean():.3f}")


def regresyon():
    """Diyabet bir yılda ne kadar ilerler?"""
    X, y = load_diabetes(return_X_y=True)
    modeller = {
        "Ridge regresyon": Ridge(alpha=0.1),
        "Rastgele orman": RandomForestRegressor(random_state=42),
    }
    print("2) Regresyon, metrik: ortalama hata, MAE (küçük olan iyi)")
    for ad, model in modeller.items():
        # scikit-learn hatayı eksi verir, bu yüzden işaretini çeviriyoruz
        hatalar = -cross_val_score(model, X, y, cv=5, scoring="neg_mean_absolute_error")
        print(f"   {ad}: {hatalar.mean():.1f}")


def kumeleme():
    """Şaraplar kimyasal özelliklerine göre 3 gruba ayrılır mı?"""
    X, gercek = load_wine(return_X_y=True)
    X = StandardScaler().fit_transform(X)
    modeller = {
        "K-Means": KMeans(n_clusters=3, n_init=10, random_state=42),
        "Hiyerarşik kümeleme": AgglomerativeClustering(n_clusters=3),
    }
    print("3) Kümeleme, metrikler: silhouette ve gerçek gruplarla uyum (1'e yakın olan iyi)")
    for ad, model in modeller.items():
        # Gerçek gruplar modele verilmez, sadece sonucu kontrol etmek için kullanılır
        grup = model.fit_predict(X)
        print(f"   {ad}: silhouette {silhouette_score(X, grup):.3f}, uyum {adjusted_rand_score(gercek, grup):.3f}")


if __name__ == "__main__":
    siniflandirma()
    regresyon()
    kumeleme()
