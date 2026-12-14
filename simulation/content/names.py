"""Pakistani given names and surnames for students and staff."""

MALE = """
Ahmed Ali Usman Hamza Bilal Hassan Hussain Umar Zain Fahad Saad Talha Abdullah Haris Danish
Faizan Shahzaib Junaid Kashif Imran Rizwan Waqas Adeel Arslan Asad Awais Ayan Daniyal Ehsan
Farhan Hammad Ibrahim Jawad Kamran Moeez Mubashir Nabeel Noman Obaid Qasim Rehan Saqib Shahid
Shoaib Sohail Taimoor Tariq Uzair Waleed Yasir Zubair Aqib Atif Burhan Faisal Haider Irfan Mohsin
Mudassir Nauman Rafay Raheel Salman Sameer Shayan Sufyan Wahab Yousuf Zohaib Anas Arham Ammar
Huzaifa Muneeb Musab Owais Rayyan Saim Shahmeer Azan Furqan Hasnain Luqman Sarmad
""".split()

FEMALE = """
Ayesha Fatima Zainab Maryam Hira Sana Iqra Amna Aiman Alishba Anam Areeba Bushra Dua Eman Faiza
Hafsa Hamna Hania Huma Javeria Kiran Laiba Mahnoor Maham Malaika Mehwish Mishal Momina Nida Noor
Rabia Rida Rimsha Saba Sadia Sara Sehrish Shiza Sidra Sumaira Tayyaba Tooba Urooj Warda Yusra
Zara Zoya Abeera Afshan Aleena Anoushay Asma Azka Fizza Hadia Humaira Isha Kainat Khadija Komal
Lubna Mahrukh Manahil Minahil Muskan Nimra Rameen Rubab Saima Sawera Shanzay Sobia Tehreem Ushna
Wajiha Zunaira Aqsa Esha Ghazal Arooj Hareem Mariam Natasha
""".split()

SURNAMES = """
Khan Ahmed Malik Butt Chaudhry Qureshi Siddiqui Sheikh Raza Hussain Iqbal Javed Akhtar Aslam
Abbasi Mirza Bhatti Rana Awan Gill Mughal Hashmi Rizvi Zaidi Jafri Naqvi Kazmi Shah Bukhari
Gondal Cheema Warraich Bajwa Sandhu Niazi Afridi Yousafzai Khattak Durrani Baloch Memon Soomro
Junejo Lodhi Tareen Kiyani Satti Janjua Abbas Haider Saleem Anwar Nawaz Farooq Rasheed Tahir
Saeed Latif Mehmood Qadir Rafiq Ansari Sethi Paracha
""".split()

assert len(set(MALE)) >= 80 and len(set(FEMALE)) >= 80 and len(set(SURNAMES)) >= 60
assert not set(MALE) & set(FEMALE)

# Staff accounts that are not teachers.
STAFF = {
    'computing@test.com': ('Nadia', 'Hameed'),
    'qa@test.com': ('Khurram', 'Shehzad'),
    'admission@test.com': ('Saima', 'Rauf'),
    'admin@test.com': ('System', 'Administrator'),
}
