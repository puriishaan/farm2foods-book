#!/usr/bin/env python3
import os, json, urllib.request, urllib.parse, time

os.makedirs("img", exist_ok=True)
UA = {"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 RootedBook/1.0"}

drive_ids = [
 "1_vinbTbuSGhir911sj-DEMdprLpnEtE-","1tMhl24iwDPbOpkeloX5rma4IsbajyQ2U",
 "17Busa-utNkN80zQfERfQxBm_mMub0-xW","15GGavOshkS6YO_1iji2DMlpLNvBVtjHy",
 "1UFX8EQXmm_a46x93hBNurxRS0eZVpek0","1bjNfvBUhRZ3ae_KZWFmGv1_PZhsNOu83",
]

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

IMG = {}
def get(url, path):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    with open(path,"wb") as f:
        f.write(data)
    return len(data)

n=0; fails=[]
for did in drive_ids:
    p = f"img/d_{did}.jpg"
    try:
        sz = get(f"https://drive.google.com/thumbnail?id={did}&sz=w1600", p)
        IMG[did] = p; n+=1
        print(f"drive {did[:10]} -> {sz//1024}KB")
    except Exception as e:
        fails.append((did,str(e)))
    time.sleep(0.2)

for i,name in enumerate(wm_files):
    ext = ".jpg" if name.lower().endswith(".jpg") else ".jpg"
    p = f"img/w{i:02d}{ext}"
    url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name)
    ok=False
    for attempt in range(3):
        try:
            sz = get(url, p); ok=True
            IMG[name] = p; n+=1
            print(f"wm {i:02d} {name[:30]:30} -> {sz//1024}KB")
            break
        except Exception as e:
            time.sleep(1.5)
    if not ok:
        fails.append((name,"download failed"))
    time.sleep(0.3)

with open("images.js","w",encoding="utf-8") as f:
    f.write("window.IMG = " + json.dumps(IMG, ensure_ascii=False) + ";\n")

print(f"\nDONE: {n} images, {len(fails)} failures")
for fk,fe in fails: print("  FAIL:", fk, fe)
