# ref -> [nome, imagem, caracteristicas]
R = {}
def add(ref, nome, img='', car=''):
    ref = ref.upper()
    if ref in R:
        if img and not R[ref][1]: R[ref][1] = img
        if car and not R[ref][2]: R[ref][2] = car
    else:
        R[ref] = [nome, img, car]
LIW='https://longislandwatch.com/collections/spinnaker-watches/products/'
