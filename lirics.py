import sys
import time

def jalanin_lirik () :
    lirik = [
        ("Kaka tabola bale", 0.08),
        ("Lia ade nona e", 0.082),
        ("Su makin manyala e ", 0.082),
        ("Kaka hati susah e", 0.082),
        ("Ade bikin kaka mete", 0.085),
        ("Tidur malam bola bale", 0.082),
        ("Sejak kaka lia ade", 0.082),
        ("Aduh tuhan ampun e (But do you feel it too) ", 0.045),
        ("Like the way i do", 0.08),
        ("Aku calon mantu terbaik mamamu ", 0.097),  
        ("Walaupun hatimu ", 0.09), 
        ("Sekeras batu ", 0.09), 
        ("Still got you on mind ", 0.09), 
        ("No matter what you do", 0.081), 


    ]

    delay = [0.51, 0.51, 0.51, 0.51, 0.51, 0.51, 0.51, 0.51, 0.51, 0.7, 0.7, 0.55, 0.49, 0.55, 0.51,  ]
    print("\n==Tabola Bale x Calon Mantu ==")
    time.sleep(0.1)
    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu :
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay[i])    
        print('')
    print("// Code by Reifan Arya")


jalanin_lirik()
