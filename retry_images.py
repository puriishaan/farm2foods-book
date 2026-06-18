#!/usr/bin/env python3
import os, json, urllib.request, urllib.parse, time

UA = {"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Safari/537.36"}
IMG = json.loads(open("images.js").read().replace("window.IMG = ","",1).rstrip(";\n"))

# full ordered wm list (index must match original w%02d naming)
wm_files = [
 "নাঙল.jpg",
 "Ploughing_the_land_in_Charoh_Mising,_Dergaon,_Assam,_India.jpg",
 "'Juwoli'-_An_apparatus_used_for_pairing_the_bulls_while_ploughing.jpg",
 "'Moi'-_An_apparatus_used_for_smoothening_soil_after_ploughing.jpg",
 "'Doli_Mari'-_An_instrument_used_for_grinding_of_soil_lumps_after_ploughing.jpg",
 "Women_planting_seedlings_at_a_paddy_field_of_Assam.jpg",
 "Birds_eye_view_of_a_paddy_field_near_Bhutiachang,_Udalguri_District.jpg",
 "The_Manas_River_Entering_Indian_Side_from_Bhutan_Himalayas.jpg",
 "Paddy_Field_in_Mushalpur,_Baksa.jpg",
 "Wet_rice_paddy_fields_in_Dibrugarh_district,_Assam,_NE_India.jpg",
 "A_rural_scene_in_Jorhat,_Assam.jpg",
 "'Larhoni'-_An_instrument_used_for_sprinkling_water_in_paddy_fields.jpg",
 "Beautuful_Paddy_Field_in_Jhanji,Sivasagar,Assam.jpg",
 "Woman_carrying_harvested_crop_Assam.jpg",
 "Dheki_Assam.jpg",
 "Woman_grinding_rice_using_a_Dhinki.JPG",
 "ঢেঁকি.jpg",
 "Dheki_at_Sandwip.jpg",
 "Dhinki_in_a_Paraja_house.jpg",
 "The_skilled_traditional_duli_maker_creates_large_bamboo_baskets,_called_Dulis,_specifically_designed_for_storing_paddy_seeds._01.jpg",
 "The_skilled_traditional_duli_maker_creates_large_bamboo_baskets,_called_Dulis,_specifically_designed_for_storing_paddy_seeds._02.jpg",
 "The_skilled_traditional_duli_maker_creates_large_bamboo_baskets,_called_Dulis,_specifically_designed_for_storing_paddy_seeds._03.jpg",
 "Bamboo_Tree_in_Goalpara.jpg",
 "'Ukhon'_-An_instrument_used_in_paddy_harvesting.jpg",
 "'Korona'-An_apparatus_used_for_spreading_out_or_amassing_paddy.jpg",
 "'Moi-toka'-_a_piece_of_bamboo_split_at_one_end_by_which_a_barrow_is_drawn,_used_in_Assam.jpg",
 "Agriculture_Hills_Jowai_Meghalaya_India_December_2012.jpg",
 "Betel_nut_plants_in_Baithalangso,Assam.jpg",
 "Bamboo_Bridge,_Meghalaya.jpg",
 "Garo_fishing_net_made_from_bamboo.jpg",
 "Typical_Bodo_Village_in_Baksa_District,_Assam.jpg",
 "A_Lonely_Tree_Amidst_a_Paddy_Field_in_Mushalpur,_Baksa.jpg",
 "Paddy_cultivation_in_Nagaon.jpg",
 "Community_fishing_at_Jonbeel_mela,_Assam.jpg",
 "Bamboo_assamese_traditional_Jakoi-Khaloi.jpg",
 "Instrument_of_fishing_-_Polo.jpg",
 "A_man_placing_Sepa_at_a_stream_to_catch_fish,_Kakoijana,_Assam.jpg",
 "Small_fishes_kept_in_a_'khaloi'.jpg",
 "Group_Fishing_at_the_occasion_of_Magh_Bihu.jpg",
]

def get(url, path):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        data = r.read()
    if len(data) < 2000: raise Exception("too small")
    open(path,"wb").write(data); return len(data)

missing = [(i,n) for i,n in enumerate(wm_files) if n not in IMG]
print("missing:", len(missing))
for rnd in range(6):
    if not missing: break
    print(f"--- round {rnd+1}, {len(missing)} left ---")
    still=[]
    for i,name in missing:
        url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name)
        try:
            sz = get(url, f"img/w{i:02d}.jpg")
            IMG[name] = f"img/w{i:02d}.jpg"
            print(f"  OK w{i:02d} {name[:34]} {sz//1024}KB")
        except Exception as e:
            still.append((i,name))
        time.sleep(7)
    missing = still
    if missing: time.sleep(20)

open("images.js","w",encoding="utf-8").write("window.IMG = "+json.dumps(IMG,ensure_ascii=False)+";\n")
print("FINAL missing:", [n for _,n in missing])
print("total mapped:", len(IMG))
