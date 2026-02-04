class Humain:
    def __init__(self, sexe, poids, taille, age):
        self.sexe = sexe
        self.poids = poids      # en kg
        self.taille = taille    # en mètres
        self.age = age

    def sexe_description(self):
        if self.sexe == "homme":
            return "C'est un homme"
        elif self.sexe == "femme":
            return "C'est une femme"
        else:
            return f"Genre déclaré : {self.sexe}"

    def imc(self):
        indice = self.poids / (self.taille ** 2)

        if indice >= 30:
            return "IMC élevé (obésité)"
        elif 16.5 <= indice < 30:
            return "IMC dans la norme"
        else:
            return "IMC trop faible"

    def categorie_age(self):
        if self.age > 65:
            return "Senior"
        elif 30 < self.age <= 65:
            return "Adulte"
        else:
            return "Jeune adulte"