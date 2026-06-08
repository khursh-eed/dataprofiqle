"""
BUILT-IN FAKER REPLACEMENT
A lightweight name/locale generator that replaces the `faker` library.
No external dependencies required.
"""

import random

# Name pools by region/locale
_FIRST_NAMES_MALE = {
    "en_US":  ["James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph", "Charles", "Thomas", "Christopher", "Daniel", "Noah", "Liam", "Mason"],
    "en_GB":  ["Oliver", "George", "Harry", "Jack", "Charlie", "Jacob", "Alfie", "Freddie", "Oscar", "Henry", "Archie", "Joshua", "William", "Edward"],
    "en_IN":  ["Aarav", "Arjun", "Rohan", "Vivek", "Rahul", "Karan", "Amit", "Suresh", "Rajesh", "Nikhil", "Siddharth", "Vikram", "Aditya", "Pranav"],
    "de_DE":  ["Lukas", "Leon", "Luca", "Jonas", "Tim", "Felix", "Maximilian", "Niklas", "Paul", "Jan", "Tobias", "Stefan", "Klaus", "Dieter"],
    "fr_FR":  ["Lucas", "Nathan", "Thomas", "Hugo", "Théo", "Mathis", "Maxime", "Raphaël", "Antoine", "Baptiste", "Pierre", "Jean", "François", "Guillaume"],
    "es_ES":  ["Alejandro", "Pablo", "Carlos", "David", "Manuel", "José", "Antonio", "Miguel", "Francisco", "Javier", "Sergio", "Adrián", "Álvaro"],
    "es_MX":  ["Juan", "Carlos", "Miguel", "José", "Luis", "Jesús", "Francisco", "Alejandro", "Ricardo", "Roberto", "Fernando", "Diego", "Eduardo"],
    "pt_BR":  ["Gabriel", "Guilherme", "Lucas", "Mateus", "Rafael", "Felipe", "Pedro", "Bruno", "João", "André", "Thiago", "Rodrigo", "Eduardo"],
    "ja_JP":  ["Haruto", "Yuto", "Sota", "Hayato", "Ren", "Takumi", "Kaito", "Shota", "Daiki", "Kenta", "Ryota", "Naoki", "Hiroshi", "Kenji"],
    "zh_CN":  ["Wei", "Fang", "Jian", "Ming", "Tao", "Lei", "Gang", "Cheng", "Bo", "Hai", "Long", "Xin", "Feng", "Hao", "Chen"],
    "ko_KR":  ["Minho", "Jungkook", "Taehyung", "Seokjin", "Yoongi", "Jimin", "Hoseok", "Namjoon", "Jihoon", "Jaehyun"],
    "ar_SA":  ["Mohammed", "Ahmed", "Ali", "Omar", "Hassan", "Ibrahim", "Khalid", "Youssef", "Abdullah", "Samir", "Tariq", "Bilal"],
    "ru_RU":  ["Dmitri", "Alexei", "Nikolai", "Sergei", "Vladimir", "Andrei", "Pavel", "Ivan", "Mikhail", "Anton", "Artem", "Evgeny"],
    "hi_IN":  ["Aarav", "Arjun", "Rohan", "Rahul", "Amit", "Suresh", "Rajesh", "Nikhil", "Siddharth", "Vikram", "Aditya", "Pranav", "Deepak"],
    "tr_TR":  ["Mehmet", "Mustafa", "Ahmet", "Ali", "Emre", "Burak", "Serkan", "Kemal", "Arda", "Hasan", "Ibrahim", "Ömer"],
    "id_ID":  ["Budi", "Eko", "Agus", "Wahyu", "Rizki", "Fajar", "Deni", "Andi", "Reza", "Bayu", "Dimas", "Yoga", "Arif"],
    "vi_VN":  ["Minh", "Hieu", "Tuan", "Long", "Duc", "Cuong", "Nam", "Hung", "Thanh", "Hai", "Phong", "Khanh"],
    "th_TH":  ["Nattapong", "Krit", "Somsak", "Chai", "Pong", "Nop", "Bot", "Tan", "Jet", "Earn"],
    "default":["Alex", "Chris", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Avery"],
}

_FIRST_NAMES_FEMALE = {
    "en_US":  ["Mary", "Patricia", "Jennifer", "Linda", "Barbara", "Susan", "Jessica", "Sarah", "Karen", "Lisa", "Emma", "Olivia", "Ava", "Isabella", "Sophia"],
    "en_GB":  ["Amelia", "Emily", "Isla", "Ava", "Olivia", "Isabelle", "Grace", "Poppy", "Sophie", "Ella", "Charlotte", "Lily", "Mia", "Freya"],
    "en_IN":  ["Priya", "Neha", "Anjali", "Pooja", "Kavya", "Divya", "Shreya", "Ananya", "Riya", "Ishita", "Sanya", "Megha", "Tanvi"],
    "de_DE":  ["Emma", "Hannah", "Mia", "Lena", "Laura", "Lea", "Leonie", "Julia", "Katharina", "Sarah", "Anna", "Lisa", "Sabrina"],
    "fr_FR":  ["Emma", "Léa", "Chloé", "Camille", "Manon", "Inès", "Clara", "Anaïs", "Lucie", "Jade", "Marie", "Sophie", "Céline"],
    "es_ES":  ["María", "Laura", "Lucía", "Ana", "Sara", "Marta", "Paula", "Carmen", "Elena", "Isabel", "Cristina", "Patricia"],
    "es_MX":  ["María", "Sofía", "Valentina", "Daniela", "Fernanda", "Camila", "Paola", "Gabriela", "Andrea", "Alejandra", "Valeria"],
    "pt_BR":  ["Ana", "Maria", "Juliana", "Amanda", "Camila", "Fernanda", "Larissa", "Patricia", "Gabriela", "Bruna", "Leticia", "Mariana"],
    "ja_JP":  ["Yui", "Hina", "Hana", "Yuna", "Mio", "Aoi", "Sakura", "Nana", "Rina", "Mei", "Akari", "Haruka", "Yuki"],
    "zh_CN":  ["Xiu", "Lan", "Mei", "Ying", "Hui", "Fang", "Na", "Juan", "Jing", "Yan", "Li", "Xin", "Dan"],
    "ko_KR":  ["Jiyeon", "Soyeon", "Hyuna", "Nayeon", "Chaeyeon", "Jisoo", "Jennie", "Rosé", "Lisa", "Tzuyu"],
    "ar_SA":  ["Fatima", "Aisha", "Maryam", "Zahra", "Nour", "Hana", "Sara", "Layla", "Rima", "Dina", "Huda"],
    "ru_RU":  ["Anastasia", "Elena", "Olga", "Natalia", "Irina", "Maria", "Tatiana", "Ekaterina", "Anna", "Yulia", "Ksenia"],
    "hi_IN":  ["Priya", "Neha", "Anjali", "Pooja", "Kavya", "Divya", "Shreya", "Ananya", "Riya", "Ishita", "Sanya", "Megha"],
    "tr_TR":  ["Ayşe", "Fatma", "Zeynep", "Elif", "Merve", "Nur", "Selin", "Deniz", "Büşra", "Gizem", "Emine"],
    "id_ID":  ["Siti", "Dewi", "Ratna", "Sri", "Wulan", "Ayu", "Citra", "Indah", "Putri", "Sari", "Rina", "Mega"],
    "vi_VN":  ["Lan", "Huong", "Nguyen", "Hoa", "Linh", "Trang", "Nhung", "Thu", "Hien", "Mai", "Dung"],
    "th_TH":  ["Ploy", "Nong", "Wan", "Aom", "Fang", "Pim", "Nan", "Kae", "May", "Joy"],
    "default":["Alex", "Chris", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Avery"],
}

_LAST_NAMES = {
    "en_US":  ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Wilson", "Taylor", "Anderson", "Thomas", "Jackson", "White", "Harris"],
    "en_GB":  ["Smith", "Jones", "Williams", "Taylor", "Davies", "Brown", "Evans", "Wilson", "Thomas", "Roberts", "Johnson", "Lewis", "Walker", "Robinson"],
    "en_IN":  ["Sharma", "Verma", "Singh", "Kumar", "Patel", "Gupta", "Rao", "Shah", "Mehta", "Joshi", "Iyer", "Nair", "Reddy", "Bose"],
    "de_DE":  ["Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann", "Schäfer", "Koch"],
    "fr_FR":  ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Leroy", "Moreau", "Simon", "Laurent"],
    "es_ES":  ["García", "Martínez", "López", "Sánchez", "González", "Pérez", "Rodríguez", "Fernández", "Torres", "Ramírez", "Cruz"],
    "es_MX":  ["González", "Hernández", "García", "Martínez", "López", "Rodríguez", "Pérez", "Sánchez", "Ramírez", "Cruz", "Flores"],
    "pt_BR":  ["Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves", "Pereira", "Lima", "Gomes", "Costa", "Ribeiro"],
    "ja_JP":  ["Sato", "Suzuki", "Takahashi", "Tanaka", "Watanabe", "Ito", "Yamamoto", "Nakamura", "Kobayashi", "Kato"],
    "zh_CN":  ["Wang", "Li", "Zhang", "Liu", "Chen", "Yang", "Huang", "Zhao", "Wu", "Zhou", "Xu", "Sun", "Ma", "Zhu"],
    "ko_KR":  ["Kim", "Lee", "Park", "Choi", "Jung", "Kang", "Cho", "Yoon", "Lim", "Han", "Oh", "Shin"],
    "ar_SA":  ["Al-Saud", "Al-Rashid", "Hassan", "Ahmed", "Mohammed", "Ali", "Khalil", "Ibrahim", "Qureshi", "Ansari"],
    "ru_RU":  ["Ivanov", "Petrov", "Sidorov", "Smirnov", "Kuznetsov", "Popov", "Volkov", "Novikov", "Morozov", "Fedorov"],
    "hi_IN":  ["Sharma", "Verma", "Singh", "Kumar", "Patel", "Gupta", "Rao", "Shah", "Mehta", "Joshi"],
    "tr_TR":  ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Yıldız", "Güneş", "Arslan", "Koç", "Aydın"],
    "id_ID":  ["Suharto", "Wahyudi", "Santoso", "Purwanto", "Suryadi", "Pranoto", "Kusuma", "Gunawan", "Nugroho"],
    "vi_VN":  ["Nguyen", "Tran", "Le", "Pham", "Hoang", "Phan", "Vu", "Dang", "Bui", "Do"],
    "th_TH":  ["Wongsawat", "Tanaka", "Srisuk", "Phongpaichit", "Kaewmanee", "Saengsawang", "Thongchua"],
    "default":["Rivera", "Nakamura", "Osei", "Mensah", "Okeke", "Diallo", "Ferreira"],
}

_CITIES = {
    "en_US":  ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix", "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"],
    "en_GB":  ["London", "Birmingham", "Manchester", "Leeds", "Glasgow", "Sheffield", "Bradford", "Edinburgh", "Liverpool", "Bristol"],
    "en_IN":  ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Lucknow"],
    "de_DE":  ["Berlin", "Hamburg", "Munich", "Cologne", "Frankfurt", "Stuttgart", "Düsseldorf", "Dortmund", "Essen", "Leipzig"],
    "fr_FR":  ["Paris", "Marseille", "Lyon", "Toulouse", "Nice", "Nantes", "Strasbourg", "Montpellier", "Bordeaux", "Lille"],
    "es_ES":  ["Madrid", "Barcelona", "Valencia", "Seville", "Zaragoza", "Málaga", "Murcia", "Palma", "Bilbao", "Alicante"],
    "es_MX":  ["Mexico City", "Guadalajara", "Monterrey", "Puebla", "Toluca", "Tijuana", "León", "Juárez", "Torreón"],
    "pt_BR":  ["São Paulo", "Rio de Janeiro", "Salvador", "Fortaleza", "Belo Horizonte", "Manaus", "Curitiba", "Recife", "Porto Alegre"],
    "ja_JP":  ["Tokyo", "Osaka", "Yokohama", "Nagoya", "Sapporo", "Kobe", "Kyoto", "Fukuoka", "Hiroshima", "Sendai"],
    "zh_CN":  ["Shanghai", "Beijing", "Guangzhou", "Shenzhen", "Chengdu", "Tianjin", "Wuhan", "Xi'an", "Hangzhou", "Chongqing"],
    "ko_KR":  ["Seoul", "Busan", "Incheon", "Daegu", "Daejeon", "Gwangju", "Suwon", "Ulsan", "Changwon"],
    "ar_SA":  ["Riyadh", "Jeddah", "Mecca", "Dubai", "Cairo", "Casablanca", "Amman", "Baghdad", "Beirut", "Damascus"],
    "ru_RU":  ["Moscow", "Saint Petersburg", "Novosibirsk", "Yekaterinburg", "Kazan", "Nizhny Novgorod", "Chelyabinsk", "Samara"],
    "hi_IN":  ["Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Surat"],
    "tr_TR":  ["Istanbul", "Ankara", "Izmir", "Bursa", "Adana", "Gaziantep", "Konya", "Antalya", "Kayseri", "Mersin"],
    "id_ID":  ["Jakarta", "Surabaya", "Bandung", "Medan", "Bekasi", "Tangerang", "Semarang", "Makassar", "Palembang"],
    "vi_VN":  ["Ho Chi Minh City", "Hanoi", "Da Nang", "Haiphong", "Can Tho", "Bien Hoa", "Nha Trang", "Hue", "Vung Tau"],
    "th_TH":  ["Bangkok", "Chiang Mai", "Pattaya", "Phuket", "Hat Yai", "Nakhon Ratchasima", "Udon Thani"],
    "default":["Lagos", "Nairobi", "Johannesburg", "Accra", "Kinshasa", "Addis Ababa", "Dar es Salaam"],
}

_COUNTRIES = {
    "en_US": "United States", "en_GB": "United Kingdom", "en_IN": "India",
    "en_AU": "Australia", "en_CA": "Canada", "de_DE": "Germany",
    "fr_FR": "France", "es_ES": "Spain", "es_MX": "Mexico", "pt_BR": "Brazil",
    "it_IT": "Italy", "nl_NL": "Netherlands", "ru_RU": "Russia",
    "pl_PL": "Poland", "sv_SE": "Sweden", "ja_JP": "Japan",
    "zh_CN": "China", "ko_KR": "South Korea", "ar_SA": "Saudi Arabia",
    "tr_TR": "Turkey", "hi_IN": "India", "bn_BD": "Bangladesh",
    "id_ID": "Indonesia", "vi_VN": "Vietnam", "th_TH": "Thailand",
    "uk_UA": "Ukraine", "cs_CZ": "Czech Republic", "ro_RO": "Romania",
    "hu_HU": "Hungary", "fi_FI": "Finland",
}

_LANGUAGES = {
    "en_US": "English", "en_GB": "English", "en_IN": "English",
    "en_AU": "English", "en_CA": "English", "de_DE": "German",
    "fr_FR": "French", "es_ES": "Spanish", "es_MX": "Spanish",
    "pt_BR": "Portuguese", "it_IT": "Italian", "nl_NL": "Dutch",
    "ru_RU": "Russian", "pl_PL": "Polish", "sv_SE": "Swedish",
    "ja_JP": "Japanese", "zh_CN": "Chinese (Mandarin)", "ko_KR": "Korean",
    "ar_SA": "Arabic", "tr_TR": "Turkish", "hi_IN": "Hindi",
    "bn_BD": "Bengali", "id_ID": "Indonesian", "vi_VN": "Vietnamese",
    "th_TH": "Thai", "uk_UA": "Ukrainian", "cs_CZ": "Czech",
    "ro_RO": "Romanian", "hu_HU": "Hungarian", "fi_FI": "Finnish",
}


class Faker:
    """Minimal Faker-compatible class using built-in name pools."""

    def __init__(self, locale: str = "en_US"):
        self.locale = locale if locale in _FIRST_NAMES_MALE else "en_US"

    @staticmethod
    def seed(n: int):
        random.seed(n)

    def _first_male(self):
        pool = _FIRST_NAMES_MALE.get(self.locale, _FIRST_NAMES_MALE["default"])
        return random.choice(pool)

    def _first_female(self):
        pool = _FIRST_NAMES_FEMALE.get(self.locale, _FIRST_NAMES_FEMALE["default"])
        return random.choice(pool)

    def _last(self):
        pool = _LAST_NAMES.get(self.locale, _LAST_NAMES["default"])
        return random.choice(pool)

    def name_male(self):
        return f"{self._first_male()} {self._last()}"

    def name_female(self):
        return f"{self._first_female()} {self._last()}"

    def name(self):
        return random.choice([self.name_male, self.name_female])()

    def city(self):
        pool = _CITIES.get(self.locale, _CITIES["default"])
        return random.choice(pool)

    def country(self):
        return _COUNTRIES.get(self.locale, "Unknown")

    def language_name(self):
        return _LANGUAGES.get(self.locale, "English")