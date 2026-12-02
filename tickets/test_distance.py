def cm_to_km(cm):
    km = cm / 100000
    print(f"""
    Jarak dalam km = {km:g} km
    """)



cm = int(input("Masukkan input dalam cm: "))
cm_to_km(cm)

