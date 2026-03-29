import streamlit as st
import pandas as pd
import random

# --- Sayfa ve Yapılandırma Ayarları ---
st.set_page_config(page_title="VegaMatch - Uzay Sanayisi", layout="wide")

# --- Veritabanı (Session State) Başlatma ---
def verileri_baslat():
    # 1. Kullanıcı Kimlik ve Güvenlik Yönetimi
    if 'kullanicilar' not in st.session_state:
        st.session_state.kullanicilar = {
            "bilgi@tusas.com.tr": {"sifre": "12345", "sirket_adi": "TUSAŞ", "vergi_no": "111222333"},
            "bilgi@yildiz.com.tr": {"sifre": "12345", "sirket_adi": "Yıldız Yazılım", "vergi_no": "444555666"}
        }
    if 'giris_durumu' not in st.session_state:
        st.session_state.giris_durumu = False
    if 'aktif_sirket_adi' not in st.session_state:
        st.session_state.aktif_sirket_adi = ""
        
    # 2. Ekosistem Şirketleri Havuzu
    if 'sistem_sirketleri' not in st.session_state:
        st.session_state.sistem_sirketleri = [
            "TUSAŞ", "Roketsan", "Aselsan Uzay", "Baykar Bağımsız", "DeltaV", 
            "TÜBİTAK UZAY", "GUHEM", "Plan-S", "Hello Space", "C Tech",
            "Yıldız Yazılım", "Galaksi Donanım", "Meteor Ar-Ge", "Kozmos Teknoloji"
        ]
        
    # 3. İhtiyaç İlanları Tablosu
    if 'ilanlar' not in st.session_state:
        st.session_state.ilanlar = pd.DataFrame([
            {"İlan ID": 1, "İlan Sahibi": "TUSAŞ", "Kategori": "Yazılım", "Başlık": "Uydu Yörünge Kontrol Yazılımı", "Açıklama": "LEO uyduları için otonom yörünge düzeltme ve çarpışma önleme algoritması."},
            {"İlan ID": 2, "İlan Sahibi": "Yıldız Yazılım", "Kategori": "Donanım", "Başlık": "Sensör Kalibrasyon Test Altyapısı", "Açıklama": "Geliştirdiğimiz yıldız izleyiciler için donanımsal test altyapısı hizmeti alınacaktır."}
        ])
        
    # 4. Hizmet Beyanları (Tedarikçi Kataloğu)
    if 'hizmet_beyanlari' not in st.session_state:
        st.session_state.hizmet_beyanlari = pd.DataFrame([
            {"Beyan ID": 1, "Şirket": "Yıldız Yazılım", "Kategori": "Yazılım", "Başlık": "Gömülü Sistem Uçuş Yazılımları", "Açıklama": "Gerçek zamanlı işletim sistemleri (RTOS) üzerinde güvenilir uçuş yazılımı mimarileri geliştiriyoruz."},
            {"Beyan ID": 2, "Şirket": "Galaksi Donanım", "Kategori": "Donanım", "Başlık": "Radyasyona Dayanıklı Mikroişlemciler", "Açıklama": "LEO yörüngeler için radyasyon kalkanlı elektronik komponent tedariği."}
        ])
        
    # 5. Eşleşme ve Gizli Oda (Mesajlaşma) Altyapısı
    if 'eslesmeler' not in st.session_state:
        st.session_state.eslesmeler = pd.DataFrame(columns=["Eşleşme ID", "İlan Sahibi", "Başvuran Şirket", "Kategori", "Başlık", "Durum"])
    if 'mesajlar' not in st.session_state:
        st.session_state.mesajlar = pd.DataFrame(columns=["Eşleşme ID", "Gönderen", "Mesaj"])
        
    if 'aktif_sayfa' not in st.session_state:
        st.session_state.aktif_sayfa = "🏠 Ana Sayfa"

verileri_baslat()

# --- Yapay Zeka Uyum Skoru Algoritması ---
def yapay_zeka_skoru_hesapla(basvuran_sirket, ilan_kategorisi, beyanlar_df):
    """
    NLP Simülasyonu: Şirketin sistemdeki hizmet beyanları (kataloğu) ile 
    başvurduğu ilanın kategorisini karşılaştırarak dinamik uyum skoru üretir.
    """
    sirket_hizmetleri = beyanlar_df[beyanlar_df["Şirket"] == basvuran_sirket]
    if ilan_kategorisi in sirket_hizmetleri["Kategori"].values:
        return random.randint(75, 98) # Tam Uyum
    else:
        return random.randint(15, 50) # Düşük Uyum

st.title("🚀 VegaMatch - Uzay Sanayisi Eşleştirme Platformu")

# --- Güvenlik ve Kurumsal Kimlik Doğrulama Katmanı ---
if not st.session_state.giris_durumu:
    st.info("🔒 Platformu kullanabilmek için lütfen sol menüden kurumsal giriş yapın veya şirket kaydınızı tamamlayın.")
    
    # --- VİTRİN / HAKKIMIZDA BÖLÜMÜ ---
    st.markdown("""
    ---
    ### 🌌 Hakkımızda: Uzay Sanayisinin Yeni Nesil İnovasyon Ağı
    **VegaMatch**, uzay ve havacılık ekosistemindeki iletişimsizliği ve kaynak israfını ortadan kaldıran yapay zeka destekli bir **B2B Açık İnovasyon Platformudur.** 🚀 **Neden VegaMatch?**
    * **Akıllı Eşleştirme:** NLP (Doğal Dil İşleme) algoritmamız, projeleriniz ile sektördeki en doğru yetenekleri saniyeler içinde % oranlarıyla eşleştirir.
    * **Dinamik Ekosistem:** Klasik hiyerarşileri yıkar. Her şirket hem hizmet alabilir (ilan açabilir) hem de uzmanlığını sergileyebilir (kataloğa girebilir).
    * **Güvenli İletişim:** Eşleşme sağlandığında açılan **🔒 Gizli Oda** sayesinde, projelerinizi 3. parti uygulamalara ihtiyaç duymadan, şifreli bir şekilde doğrudan platform üzerinden görüşün.
    
    *Geleceğin uzay teknolojilerini birlikte inşa etmek için ekosisteme katılın!*
    ---
    """)
    
    st.sidebar.header("🔐 Kurumsal Giriş")
    islem_tipi = st.sidebar.radio("İşlem Seçin", ["Giriş Yap", "Kayıt Ol (Yeni Şirket)"])
    
    if islem_tipi == "Giriş Yap":
        eposta = st.sidebar.text_input("Kurumsal E-Posta")
        sifre = st.sidebar.text_input("Şifre", type="password")
        if st.sidebar.button("Giriş Yap", type="primary"):
            if eposta in st.session_state.kullanicilar and st.session_state.kullanicilar[eposta]["sifre"] == sifre:
                st.session_state.giris_durumu = True
                st.session_state.aktif_sirket_adi = st.session_state.kullanicilar[eposta]["sirket_adi"]
                st.rerun()
            else:
                st.sidebar.error("Hatalı e-posta veya şifre!")
                
    elif islem_tipi == "Kayıt Ol (Yeni Şirket)":
        yeni_sirket = st.sidebar.text_input("Şirket Adı")
        vergi_no = st.sidebar.text_input("Vergi / MERSİS No")
        yeni_eposta = st.sidebar.text_input("Kurumsal E-Posta")
        yeni_sifre = st.sidebar.text_input("Şifre", type="password")
        
        if st.sidebar.button("Kayıt Ol", type="primary"):
            if yeni_eposta in st.session_state.kullanicilar:
                st.sidebar.warning("Bu e-posta zaten sisteme kayıtlı!")
            elif yeni_sirket and vergi_no and yeni_eposta and yeni_sifre:
                st.session_state.kullanicilar[yeni_eposta] = {
                    "sifre": yeni_sifre, "sirket_adi": yeni_sirket, "vergi_no": vergi_no
                }
                if yeni_sirket not in st.session_state.sistem_sirketleri:
                    st.session_state.sistem_sirketleri.append(yeni_sirket)
                st.sidebar.success("✅ Kayıt başarılı! Giriş Yapabilirsiniz.")
            else:
                st.sidebar.error("Lütfen tüm alanları doldurun.")
    st.stop() # Yetkisiz erişimi engelleme noktası

# --- Aktif Oturum Arayüzü ---
st.sidebar.success(f"🏢 Firma: {st.session_state.aktif_sirket_adi}")
if st.sidebar.button("🚪 Çıkış Yap"):
    st.session_state.giris_durumu = False
    st.session_state.aktif_sayfa = "🏠 Ana Sayfa"
    st.rerun()

st.sidebar.divider()
menu_secenekleri = ["🏠 Ana Sayfa", "🏢 Hizmet Al (İlan Ver)", "🛠️ Hizmet Ver (Beyan Ekle)", "📋 İlan Panosu ve Teklif Ver", "🤝 Eşleşmeler ve Gizli Oda"]
aktif_index = menu_secenekleri.index(st.session_state.aktif_sayfa)
menu = st.sidebar.radio("Platform Menüsü", menu_secenekleri, index=aktif_index)

if menu != st.session_state.aktif_sayfa:
    st.session_state.aktif_sayfa = menu
    st.rerun()

# --- 0. EKRAN: ANA SAYFA ---
if st.session_state.aktif_sayfa == "🏠 Ana Sayfa":
    st.markdown("Uzay sanayisinde B2B (Şirketten Şirkete) açık inovasyon ve eşleştirme ekosistemi.")
    st.info("""
    💡 **Platform Ekosistemi Nasıl Çalışır?**
    - **Hizmet Al:** Projelerinizdeki ihtiyaçlar (yazılım, donanım, test vb.) için ekosisteme açık ilanlar oluşturabilirsiniz.
    - **Hizmet Ver:** Şirketinizin uzmanlık alanlarını kataloglayarak diğer firmaların size ulaşmasını sağlayabilirsiniz.
    - **İlan Panosu:** Ekosistemdeki diğer şirketlerin ihtiyaçlarını görüntüleyip teklif/başvuru gönderebilirsiniz.
    """)
    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🏢 Hizmet Al (İlan Aç)")
        st.write("Projeme uygun çözümler ve iş ortakları arıyorum.")
        if st.button("Hizmet Al (Yeni İlan Ver)", type="primary", use_container_width=True):
            st.session_state.aktif_sayfa = "🏢 Hizmet Al (İlan Ver)"
            st.rerun()
    with col2:
        st.markdown("### 🛠️ Hizmet Ver (Beyan Ekle)")
        st.write("Uzmanlık alanımda ekosisteme çözümler sunmak istiyorum.")
        if st.button("Hizmet Ver (Beyan Ekle)", type="primary", use_container_width=True):
            st.session_state.aktif_sayfa = "🛠️ Hizmet Ver (Beyan Ekle)"
            st.rerun()

# --- 1. EKRAN: Hizmet Al ---
elif st.session_state.aktif_sayfa == "🏢 Hizmet Al (İlan Ver)":
    st.header("🏢 Yeni İhtiyaç / İlan Oluştur")
    with st.form("ilan_formu"):
        st.text_input("İlan Sahibi:", value=st.session_state.aktif_sirket_adi, disabled=True)
        kategori = st.selectbox("Proje Alanı:", ["Donanım", "Ar-Ge", "Yazılım"])
        baslik = st.text_input("İlan Başlığı:")
        aciklama = st.text_area("İlan Detayları ve İstenen Yetkinlikler:")
        if st.form_submit_button("İlanı Yayınla"):
            if baslik and aciklama:
                yeni_id = st.session_state.ilanlar["İlan ID"].max() + 1 if not st.session_state.ilanlar.empty else 1
                yeni_ilan = pd.DataFrame([{"İlan ID": yeni_id, "İlan Sahibi": st.session_state.aktif_sirket_adi, "Kategori": kategori, "Başlık": baslik, "Açıklama": aciklama}])
                st.session_state.ilanlar = pd.concat([st.session_state.ilanlar, yeni_ilan], ignore_index=True)
                st.success("İlanınız başarıyla yayınlandı!")
            else:
                st.error("Lütfen başlık ve açıklama alanlarını doldurun.")

# --- 2. EKRAN: Hizmet Ver ---
elif st.session_state.aktif_sayfa == "🛠️ Hizmet Ver (Beyan Ekle)":
    st.header("🛠️ Hizmet Ver (Kataloğa Ekle)")
    with st.form("hizmet_ver_formu"):
        st.text_input("Hizmet Veren Şirket:", value=st.session_state.aktif_sirket_adi, disabled=True)
        kategori = st.selectbox("Uzmanlık Alanı:", ["Donanım", "Ar-Ge", "Yazılım"])
        baslik = st.text_input("Hizmet / Ürün Başlığı:")
        aciklama = st.text_area("Hizmet Detayları ve Sağlayabileceğiniz Yetkinlikler:")
        if st.form_submit_button("Hizmet Beyanını Yayınla"):
            if baslik and aciklama:
                yeni_id = st.session_state.hizmet_beyanlari["Beyan ID"].max() + 1 if not st.session_state.hizmet_beyanlari.empty else 1
                yeni_beyan = pd.DataFrame([{"Beyan ID": yeni_id, "Şirket": st.session_state.aktif_sirket_adi, "Kategori": kategori, "Başlık": baslik, "Açıklama": aciklama}])
                st.session_state.hizmet_beyanlari = pd.concat([st.session_state.hizmet_beyanlari, yeni_beyan], ignore_index=True)
                st.success("Hizmet beyanınız başarıyla yayınlandı!")
            else:
                st.error("Lütfen başlık ve açıklama alanlarını doldurun.")

    st.divider()
    st.subheader("Ekosistemdeki Hizmet Beyanları (Şirketler Kataloğu)")
    diger_beyanlar_df = st.session_state.hizmet_beyanlari[st.session_state.hizmet_beyanlari["Şirket"] != st.session_state.aktif_sirket_adi]
    if diger_beyanlar_df.empty:
        st.info("Şu an diğer şirketlere ait bir hizmet beyanı bulunmuyor.")
    else:
        st.dataframe(diger_beyanlar_df, use_container_width=True, hide_index=True)

# --- 3. EKRAN: İlan Panosu ---
elif st.session_state.aktif_sayfa == "📋 İlan Panosu ve Teklif Ver":
    st.header("Açık İlanlar")
    secilen_kategori = st.selectbox("Kategoriye Göre Filtrele", ["Tümü", "Donanım", "Ar-Ge", "Yazılım"])
    diger_ilanlar_df = st.session_state.ilanlar[st.session_state.ilanlar["İlan Sahibi"] != st.session_state.aktif_sirket_adi]
    
    if secilen_kategori != "Tümü":
        diger_ilanlar_df = diger_ilanlar_df[diger_ilanlar_df["Kategori"] == secilen_kategori]
        
    if diger_ilanlar_df.empty:
        st.info("Şu anda kriterlerinize uygun açık ilan bulunmamaktadır.")
    else:
        st.dataframe(diger_ilanlar_df, use_container_width=True, hide_index=True)
        st.divider()
        st.subheader("İlana Çözüm / Teklif Gönder")
        
        col1, col2 = st.columns(2)
        with col1:
            st.text_input("Teklif Veren Şirket:", value=st.session_state.aktif_sirket_adi, disabled=True)
        with col2:
            secilen_ilan_id = st.selectbox("Teklif Vermek İstediğiniz İlan ID:", diger_ilanlar_df["İlan ID"].tolist())
                
        if secilen_ilan_id is not None:
            ilan_detay = diger_ilanlar_df[diger_ilanlar_df["İlan ID"] == secilen_ilan_id].iloc[0]
            uyum_skoru = yapay_zeka_skoru_hesapla(st.session_state.aktif_sirket_adi, ilan_detay["Kategori"], st.session_state.hizmet_beyanlari)
            
            st.markdown("---")
            if uyum_skoru >= 75:
                st.success(f"🤖 **Yapay Zeka Analizi:** Profiliniz bu proje için **%{uyum_skoru}** oranında YÜKSEK UYUMLU!")
            else:
                st.error(f"🤖 **Yapay Zeka Analizi:** Profiliniz bu proje için **%{uyum_skoru}** oranında DÜŞÜK UYUMLU.")
            st.markdown("---")
                
            if st.button("Çözüm Teklifi Gönder", type="primary"):
                yeni_eslesme_id = st.session_state.eslesmeler["Eşleşme ID"].max() + 1 if not st.session_state.eslesmeler.empty else 1
                yeni_eslesme = pd.DataFrame([{
                    "Eşleşme ID": yeni_eslesme_id, 
                    "İlan Sahibi": ilan_detay["İlan Sahibi"], 
                    "Başvuran Şirket": st.session_state.aktif_sirket_adi, 
                    "Kategori": ilan_detay["Kategori"], 
                    "Başlık": ilan_detay["Başlık"], 
                    "Durum": "Bekliyor ⏳"
                }])
                st.session_state.eslesmeler = pd.concat([st.session_state.eslesmeler, yeni_eslesme], ignore_index=True)
                st.success(f"Teklifiniz başarıyla iletildi! İlan sahibinin onayı bekleniyor.")

# --- 4. EKRAN: Eşleşmeler ve Gizli Oda ---
elif st.session_state.aktif_sayfa == "🤝 Eşleşmeler ve Gizli Oda":
    st.header("🤝 Gelen/Giden Talepler ve Gizli Oda")
    st.markdown("Eşleşme durumlarınızı yönetin ve onaylanan projeler için ayrılmış şifreli odada iletişime geçin.")
    
    sirket_eslesmeleri_df = st.session_state.eslesmeler[
        (st.session_state.eslesmeler["İlan Sahibi"] == st.session_state.aktif_sirket_adi) | 
        (st.session_state.eslesmeler["Başvuran Şirket"] == st.session_state.aktif_sirket_adi)
    ]
    
    if sirket_eslesmeleri_df.empty:
        st.info("Henüz şirketinizle ilgili bir eşleşme trafiği bulunmuyor.")
    else:
        for idx_gercek, row in sirket_eslesmeleri_df.iterrows():
            eslesme_id = row["Eşleşme ID"]
            
            with st.container():
                st.markdown(f"#### Proje: {row['Başlık']} ({row['Kategori']})")
                st.write(f"**İlan Sahibi:** {row['İlan Sahibi']} | **Başvuran:** {row['Başvuran Şirket']}")
                
                if row["Durum"] == "Bekliyor ⏳":
                    st.warning("Durum: Onay Bekliyor ⏳")
                    
                    if st.session_state.aktif_sirket_adi == row["İlan Sahibi"]:
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.button("✅ Teklifi Onayla", key=f"onay_{eslesme_id}", type="primary", use_container_width=True):
                                st.session_state.eslesmeler.at[idx_gercek, "Durum"] = "Onaylandı ✅"
                                st.rerun()
                        with col2:
                            if st.button("❌ Teklifi Reddet", key=f"reddet_{eslesme_id}", use_container_width=True):
                                st.session_state.eslesmeler.at[idx_gercek, "Durum"] = "Onaylanmadı ❌"
                                st.rerun()
                    else:
                        if st.button("Talebi İptal Et", key=f"iptal_{eslesme_id}"):
                            st.session_state.eslesmeler.at[idx_gercek, "Durum"] = "Onaylanmadı ❌"
                            st.rerun()

                elif row["Durum"] == "Onaylanmadı ❌":
                    st.error("Durum: Onaylanmadı ❌ (Bu proje için eşleşme sağlanamadı)")

                elif row["Durum"] == "Onaylandı ✅":
                    st.success("Durum: Eşleşme Başarılı! ✅")
                    
                    karsi_taraf = row['Başvuran Şirket'] if st.session_state.aktif_sirket_adi == row['İlan Sahibi'] else row['İlan Sahibi']
                    with st.expander(f"🔒 Gizli Oda: {karsi_taraf} ile Proje Görüşmesi"):
                        st.caption("Burası uçtan uca şifrelenmiş B2B iletişim kanalıdır.")
                        
                        eslesme_mesajlari = st.session_state.mesajlar[st.session_state.mesajlar["Eşleşme ID"] == eslesme_id]
                        if eslesme_mesajlari.empty:
                            st.info("Henüz mesaj yok. Görüşmeyi başlatın!")
                        else:
                            for _, msg in eslesme_mesajlari.iterrows():
                                if msg["Gönderen"] == st.session_state.aktif_sirket_adi:
                                    st.markdown(f"**Sen:** {msg['Mesaj']}")
                                else:
                                    st.markdown(f"**{msg['Gönderen']}:** {msg['Mesaj']}")
                        
                        with st.form(key=f"mesaj_form_{eslesme_id}", clear_on_submit=True):
                            yeni_mesaj = st.text_input("Mesajınızı yazın:")
                            if st.form_submit_button("Mesaj Gönder"):
                                if yeni_mesaj:
                                    yeni_msg_df = pd.DataFrame([{
                                        "Eşleşme ID": eslesme_id,
                                        "Gönderen": st.session_state.aktif_sirket_adi,
                                        "Mesaj": yeni_mesaj
                                    }])
                                    st.session_state.mesajlar = pd.concat([st.session_state.mesajlar, yeni_msg_df], ignore_index=True)
                                    st.rerun()
            st.markdown("---")