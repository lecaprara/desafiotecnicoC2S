from app.client import send_request
from app.nlp_parser import parse_user_input


def main():
    continuar = True
    while continuar:
        print("Fala, Leandro! 👋 Me diz com suas palavras o tipo de carro que você tá procurando.")
        user_input = input("\nPode mandar: ")

        filters = parse_user_input(user_input)
        print(f"\nLegal! Entendi os seguintes filtros: {filters}")
        print("Vou buscar os carros que se encaixam nisso... 🔍")

        results = send_request(filters)

        if results:
            print(
                f"\nEncontrei {len(results)} carro(s) que podem te interessar:\n")
            for car in results:
                print(
                    f"- {car.brand} {car.model} ({car.year}) | {car.color}, {car.car_body.style}, R${car.price:,.2f}")
            print("Quer continuar buscando?")
            resposta = input()

            continuar = True if resposta == 'sim' else False

        else:
            print(
                "\nHmm... não achei nada com esses critérios. Quer tentar com outra descrição?")


if __name__ == "__main__":
    main()
