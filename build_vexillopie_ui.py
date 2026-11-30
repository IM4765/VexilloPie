import json
from pathlib import Path

root = Path(".")
out_html = root / "templates" / "my-app" / "index.html"
pack_path = root / "packs" / "flags-pack.json"

# (Name, Category, Region, Capital, Currency, OfficialLanguages, Ratio, Lat, Lon, Hex1, Hex2, Hex3, Symbol)
RAW_FLAGS = [
    ("Afghanistan", "Country", "Asia", "Kabul", "Afghani (AFN)", "Pashto, Dari", "2:3", 33.94, 67.71, "#000000", "#BF0000", "#007A36", "Vertical black, red, and green bands with national emblem."),
    ("Albania", "Country", "Europe", "Tirana", "Albanian lek (ALL)", "Albanian", "5:7", 41.15, 20.17, "#E41E20", "#000000", "#E41E20", "Crimson field with centered double-headed black eagle."),
    ("Algeria", "Country", "Africa", "Algiers", "Algerian dinar (DZD)", "Arabic, Tamazight", "2:3", 28.03, 1.66, "#006233", "#FFFFFF", "#D21034", "Green and white vertical halves with red star and crescent."),
    ("Andorra", "Country", "Europe", "Andorra la Vella", "Euro (EUR)", "Catalan", "7:10", 42.55, 1.60, "#10069F", "#FEDA00", "#D50032", "Blue, yellow, and red vertical tricolour with coat of arms."),
    ("Angola", "Country", "Africa", "Luanda", "Kwanza (AOA)", "Portuguese", "2:3", -11.20, 17.87, "#CC092F", "#000000", "#FFCB00", "Red and black horizontal halves with yellow gear, machete, and star."),
    ("Antigua and Barbuda", "Country", "North America", "Saint John's", "East Caribbean dollar (XCD)", "English", "2:3", 17.06, -61.80, "#CE1126", "#000000", "#0072C6", "Rising sun, blue band, black field, and red flanking triangles."),
    ("Argentina", "Country", "South America", "Buenos Aires", "Argentine peso (ARS)", "Spanish", "9:14", -38.42, -63.62, "#74ACDF", "#FFFFFF", "#F6B40E", "Sky-blue and white horizontal bands with Sun of May."),
    ("Armenia", "Country", "Asia", "Yerevan", "Dram (AMD)", "Armenian", "1:2", 40.07, 45.04, "#D90012", "#0033A0", "#F2A800", "Horizontal red, blue, and apricot bands."),
    ("Australia", "Country", "Oceania", "Canberra", "Australian dollar (AUD)", "None constitutional (English de facto)", "1:2", -25.27, 133.78, "#00008B", "#FFFFFF", "#FF0000", "Blue ensign with Union Jack, Commonwealth Star, and Southern Cross."),
    ("Austria", "Country", "Europe", "Vienna", "Euro (EUR)", "German", "2:3", 47.52, 14.55, "#ED2939", "#FFFFFF", "#ED2939", "Red-white-red horizontal tricolour."),
    ("Azerbaijan", "Country", "Asia", "Baku", "Azerbaijani manat (AZN)", "Azerbaijani", "1:2", 40.14, 47.58, "#00B5E2", "#EF3340", "#509E2F", "Blue, red, and green horizontal bands with white crescent and star."),
    ("Bahamas", "Country", "North America", "Nassau", "Bahamian dollar (BSD)", "English", "1:2", 25.03, -77.40, "#00778B", "#FFC72C", "#000000", "Aquamarine and gold horizontal stripes with black hoist triangle."),
    ("Bahrain", "Country", "Asia", "Manama", "Bahraini dinar (BHD)", "Arabic", "3:5", 26.07, 50.56, "#CE1126", "#FFFFFF", "#CE1126", "White hoist band with five-point serrated edge beside crimson field."),
    ("Bangladesh", "Country", "Asia", "Dhaka", "Taka (BDT)", "Bengali", "3:5", 23.68, 90.36, "#006A4E", "#F42A41", "#006A4E", "Crimson disc slightly offset toward hoist on dark green field."),
    ("Barbados", "Country", "North America", "Bridgetown", "Barbadian dollar (BBD)", "English", "2:3", 13.19, -59.54, "#00267F", "#FFC726", "#00267F", "Ultramarine and gold vertical bands with black trident head."),
    ("Belarus", "Country", "Europe", "Minsk", "Belarusian ruble (BYN)", "Belarusian, Russian", "1:2", 53.71, 27.95, "#C8313E", "#4AA657", "#FFFFFF", "Red and green horizontal bands with traditional ornament."),
    ("Belgium", "Country", "Europe", "Brussels", "Euro (EUR)", "Dutch, French, German", "13:15", 50.50, 4.47, "#000000", "#FDDA24", "#EF3340", "Vertical black, yellow, and red tricolour."),
    ("Belize", "Country", "North America", "Belmopan", "Belize dollar (BZD)", "English", "2:3", 17.19, -88.50, "#003F87", "#D90F19", "#FFFFFF", "Royal blue field with red borders and central coat of arms."),
    ("Benin", "Country", "Africa", "Porto-Novo", "West African CFA franc (XOF)", "French", "2:3", 9.31, 2.32, "#008751", "#FCD116", "#E8112D", "Green hoist band with yellow and red horizontal fly bands."),
    ("Bhutan", "Country", "Asia", "Thimphu", "Ngultrum (BTN)", "Dzongkha", "2:3", 27.51, 90.43, "#FF4E12", "#FFD520", "#FFFFFF", "Diagonally divided yellow and orange field with white Thunder Dragon."),
    ("Bolivia", "Country", "South America", "Sucre (constitutional); La Paz (seat of government)", "Boliviano (BOB)", "Spanish, Quechua, Aymara, 34 others", "15:22", -16.29, -63.59, "#D52B1E", "#F9E300", "#007934", "Horizontal red, yellow, and green bands."),
    ("Bosnia and Herzegovina", "Country", "Europe", "Sarajevo", "Convertible mark (BAM)", "Bosnian, Croatian, Serbian", "1:2", 43.92, 17.68, "#002395", "#FECB00", "#FFFFFF", "Blue field with yellow triangle and white stars."),
    ("Botswana", "Country", "Africa", "Gaborone", "Pula (BWP)", "English, Setswana", "2:3", -22.33, 24.68, "#75AADB", "#000000", "#FFFFFF", "Light blue field with black horizontal stripe fimbriated in white."),
    ("Brazil", "Country", "South America", "Brasília", "Real (BRL)", "Portuguese", "7:10", -14.24, -51.93, "#009B3A", "#FFDF00", "#002776", "Green field, yellow lozenge, starry blue celestial globe."),
    ("Brunei", "Country", "Asia", "Bandar Seri Begawan", "Brunei dollar (BND)", "Malay", "1:2", 4.54, 114.73, "#F7E017", "#FFFFFF", "#000000", "Yellow field with white and black diagonal bands and red crest."),
    ("Bulgaria", "Country", "Europe", "Sofia", "Lev (BGN)", "Bulgarian", "3:5", 42.73, 25.49, "#FFFFFF", "#00966E", "#D62612", "Horizontal white, green, and red bands."),
    ("Burkina Faso", "Country", "Africa", "Ouagadougou", "West African CFA franc (XOF)", "French", "2:3", 12.24, -1.56, "#EF2B2D", "#009E49", "#FCD116", "Red and green horizontal halves with centered yellow five-point star."),
    ("Burundi", "Country", "Africa", "Gitega", "Burundian franc (BIF)", "Kirundi, French, English", "3:5", -3.37, 29.92, "#1EB53A", "#CE1126", "#FFFFFF", "White saltire dividing red and green quarters with central disc and stars."),
    ("Cabo Verde", "Country", "Africa", "Praia", "Cape Verdean escudo (CVE)", "Portuguese", "3:5", 16.00, -24.01, "#003893", "#FFFFFF", "#CF2027", "Blue field with white-bordered red stripe and circle of ten gold stars."),
    ("Cambodia", "Country", "Asia", "Phnom Penh", "Riel (KHR)", "Khmer", "2:3", 12.57, 104.99, "#032EA1", "#E00025", "#FFFFFF", "Blue and red horizontal bands with white three-towered Angkor Wat."),
    ("Cameroon", "Country", "Africa", "Yaoundé", "Central African CFA franc (XAF)", "French, English", "2:3", 7.37, 12.35, "#007A5E", "#CE1126", "#FCD116", "Vertical green, red, and yellow bands with gold star on center stripe."),
    ("Canada", "Country", "North America", "Ottawa", "Canadian dollar (CAD)", "English, French", "1:2", 56.13, -106.35, "#D80621", "#FFFFFF", "#D80621", "Canadian pale with 11-point red maple leaf."),
    ("Central African Republic", "Country", "Africa", "Bangui", "Central African CFA franc (XAF)", "Sango, French", "3:5", 6.61, 20.94, "#003082", "#289728", "#FFCE00", "Four horizontal stripes with red vertical band and yellow star."),
    ("Chad", "Country", "Africa", "N'Djamena", "Central African CFA franc (XAF)", "French, Arabic", "2:3", 15.45, 18.73, "#002664", "#FECB00", "#C60C30", "Vertical blue, gold, and red tricolour."),
    ("Chile", "Country", "South America", "Santiago", "Chilean peso (CLP)", "Spanish", "2:3", -35.68, -71.54, "#FFFFFF", "#D52B1E", "#0039A6", "White upper and red lower fields with blue canton star."),
    ("China", "Country", "Asia", "Beijing", "Renminbi / Yuan (CNY)", "Standard Chinese", "2:3", 35.86, 104.20, "#DE2910", "#FFDE00", "#DE2910", "Red field with large gold star and four smaller stars."),
    ("Colombia", "Country", "South America", "Bogotá", "Colombian peso (COP)", "Spanish", "2:3", 4.57, -74.30, "#FCD116", "#003893", "#CE1126", "Wide yellow upper band over blue and red lower bands."),
    ("Comoros", "Country", "Africa", "Moroni", "Comorian franc (KMF)", "Comorian, Arabic, French", "3:5", -11.88, 43.87, "#FCD116", "#FFFFFF", "#EF2B2D", "Four horizontal stripes with green hoist triangle, crescent, and stars."),
    ("Congo, Democratic Republic of the", "Country", "Africa", "Kinshasa", "Congolese franc (CDF)", "French", "3:4", -4.04, 21.76, "#007FFF", "#F7D618", "#CE1021", "Sky-blue field with diagonal red stripe bordered in yellow and star."),
    ("Congo, Republic of the", "Country", "Africa", "Brazzaville", "Central African CFA franc (XAF)", "French", "2:3", -0.23, 15.83, "#009543", "#FBDE4A", "#DC241F", "Green and red triangles divided by a diagonal yellow band."),
    ("Costa Rica", "Country", "North America", "San José", "Costa Rican colón (CRC)", "Spanish", "3:5", 9.75, -83.75, "#002B7F", "#FFFFFF", "#CE1126", "Blue, white, wider red, white, and blue horizontal stripes."),
    ("Côte d'Ivoire", "Country", "Africa", "Yamoussoukro", "West African CFA franc (XOF)", "French", "2:3", 7.54, -5.55, "#F77F00", "#FFFFFF", "#009E60", "Vertical orange, white, and green tricolour."),
    ("Croatia", "Country", "Europe", "Zagreb", "Euro (EUR)", "Croatian", "1:2", 45.10, 15.20, "#FF0000", "#FFFFFF", "#171796", "Red, white, and blue horizontal tricolour with checkered shield."),
    ("Cuba", "Country", "North America", "Havana", "Cuban peso (CUP)", "Spanish", "1:2", 21.52, -77.78, "#002A8F", "#FFFFFF", "#CF142B", "Blue and white stripes with red hoist triangle and white star."),
    ("Cyprus", "Country", "Europe", "Nicosia", "Euro (EUR)", "Greek, Turkish", "3:5", 35.13, 33.43, "#FFFFFF", "#D47600", "#4E5B31", "White field with copper-orange island map and olive branches."),
    ("Czechia", "Country", "Europe", "Prague", "Czech koruna (CZK)", "Czech, Slovak", "2:3", 49.82, 15.47, "#FFFFFF", "#D7141A", "#11457E", "White and red horizontal halves with blue hoist triangle."),
    ("Denmark", "Country", "Europe", "Copenhagen", "Danish krone (DKK)", "Danish", "28:37", 56.26, 9.50, "#C8102E", "#FFFFFF", "#C8102E", "Dannebrog red field with white Nordic cross."),
    ("Djibouti", "Country", "Africa", "Djibouti", "Djiboutian franc (DJF)", "Arabic, French", "2:3", 11.83, 42.59, "#6AB2E7", "#12AD2B", "#D7141A", "Light blue and green halves with white triangle and red star."),
    ("Dominica", "Country", "North America", "Roseau", "East Caribbean dollar (XCD)", "English", "1:2", 15.41, -61.37, "#006B3F", "#FCD116", "#D41C30", "Green field with cross stripes, red disc, ten stars, and Sisserou parrot."),
    ("Dominican Republic", "Country", "North America", "Santo Domingo", "Dominican peso (DOP)", "Spanish", "2:3", 18.74, -70.16, "#002D62", "#CE1126", "#FFFFFF", "Quartered blue and red panels divided by white cross and coat of arms."),
    ("Ecuador", "Country", "South America", "Quito", "US dollar (USD)", "Spanish", "2:3", -1.83, -78.18, "#FFD100", "#034EA2", "#ED1C24", "Wide yellow band over blue and red bands with central coat of arms."),
    ("Egypt", "Country", "Africa", "Cairo", "Egyptian pound (EGP)", "Arabic", "2:3", 26.82, 30.80, "#CE1126", "#FFFFFF", "#000000", "Horizontal red, white, and black bands with Eagle of Saladin."),
    ("El Salvador", "Country", "North America", "San Salvador", "US dollar (USD); Bitcoin legal tender", "Spanish", "189:335", 13.79, -88.90, "#0F47AF", "#FFFFFF", "#0F47AF", "Blue and white horizontal stripes with central coat of arms."),
    ("Equatorial Guinea", "Country", "Africa", "Malabo", "Central African CFA franc (XAF)", "Spanish, French, Portuguese", "2:3", 1.65, 10.27, "#3E9A00", "#FFFFFF", "#E32118", "Green, white, and red horizontal bands with blue triangle and emblem."),
    ("Eritrea", "Country", "Africa", "Asmara", "Nakfa (ERN)", "Tigrinya, Arabic, English (working)", "1:2", 15.18, 39.78, "#12AD2B", "#EA0437", "#4189DD", "Red triangle separating green and blue triangles with gold olive wreath."),
    ("Estonia", "Country", "Europe", "Tallinn", "Euro (EUR)", "Estonian", "7:11", 58.60, 25.01, "#0072CE", "#000000", "#FFFFFF", "Horizontal blue, black, and white tricolour."),
    ("Eswatini", "Country", "Africa", "Mbabane (administrative); Lobamba (legislative)", "Lilangeni (SZL); South African rand (ZAR)", "Swazi, English", "2:3", -26.52, 31.47, "#3E5EB9", "#FFD900", "#B11623", "Blue and red stripes bordered in gold with Nguni shield and spears."),
    ("Ethiopia", "Country", "Africa", "Addis Ababa", "Birr (ETB)", "Amharic, Afar, Oromo, Somali, Tigrinya", "1:2", 9.15, 40.49, "#078930", "#FCDD09", "#DA121A", "Green, yellow, and red horizontal bands with blue disc and gold star."),
    ("Fiji", "Country", "Oceania", "Suva", "Fijian dollar (FJD)", "English, Fijian, Fiji Hindi", "1:2", -17.71, 178.07, "#68BFE3", "#FFFFFF", "#CE1126", "Light blue ensign with Union Jack and shield of St. George and lions."),
    ("Finland", "Country", "Europe", "Helsinki", "Euro (EUR)", "Finnish, Swedish", "11:18", 61.92, 25.75, "#FFFFFF", "#003580", "#FFFFFF", "Siniristilippu white field with blue Nordic cross."),
    ("France", "Country", "Europe", "Paris", "Euro (EUR)", "French", "2:3", 46.23, 2.21, "#0055A4", "#FFFFFF", "#EF4135", "Vertical blue, white, and red tricolour."),
    ("Gabon", "Country", "Africa", "Libreville", "Central African CFA franc (XAF)", "French", "3:4", -0.80, 11.61, "#009E60", "#FCD116", "#3A75C4", "Horizontal green, yellow, and blue bands."),
    ("Gambia", "Country", "Africa", "Banjul", "Dalasi (GMD)", "English", "2:3", 13.44, -15.31, "#CE1126", "#0C1C8C", "#3A7728", "Red, blue, and green horizontal bands separated by white fimbriations."),
    ("Georgia", "Country", "Asia", "Tbilisi", "Lari (GEL)", "Georgian", "2:3", 42.32, 43.36, "#FFFFFF", "#FF0000", "#FFFFFF", "White field with large central red cross and four smaller crosslets."),
    ("Germany", "Country", "Europe", "Berlin", "Euro (EUR)", "German", "3:5", 51.17, 10.45, "#000000", "#DD0000", "#FFCE00", "Horizontal black, red, and gold tricolour."),
    ("Ghana", "Country", "Africa", "Accra", "Ghana cedi (GHS)", "English", "2:3", 7.95, -1.02, "#CE1126", "#FCD116", "#006B3F", "Horizontal red, gold, and green bands with central black star."),
    ("Greece", "Country", "Europe", "Athens", "Euro (EUR)", "Greek", "2:3", 39.07, 21.82, "#0D5EAF", "#FFFFFF", "#0D5EAF", "Nine alternating blue and white stripes with canton cross."),
    ("Grenada", "Country", "North America", "St. George's", "East Caribbean dollar (XCD)", "English", "3:5", 12.12, -61.68, "#CE1126", "#FCD116", "#007A5E", "Red border with gold stars, green and yellow triangles, and nutmeg pod."),
    ("Guatemala", "Country", "North America", "Guatemala City", "Quetzal (GTQ)", "Spanish", "5:8", 15.78, -90.23, "#4997D0", "#FFFFFF", "#4997D0", "Sky-blue and white vertical bands with central coat of arms and quetzal."),
    ("Guinea", "Country", "Africa", "Conakry", "Guinean franc (GNF)", "French", "2:3", 9.95, -9.70, "#CE1126", "#FCD116", "#009460", "Vertical red, yellow, and green tricolour."),
    ("Guinea-Bissau", "Country", "Africa", "Bissau", "West African CFA franc (XOF)", "Portuguese", "1:2", 11.80, -15.18, "#FCD116", "#009E49", "#CE1126", "Red hoist band with black star and yellow and green horizontal bands."),
    ("Guyana", "Country", "South America", "Georgetown", "Guyanese dollar (GYD)", "English", "3:5", 4.86, -58.93, "#009E49", "#FCD116", "#CE1126", "Green field with gold and red triangles bordered in white and black."),
    ("Haiti", "Country", "North America", "Port-au-Prince", "Gourde (HTG)", "French, Haitian Creole", "3:5", 18.97, -72.29, "#00209F", "#D21034", "#FFFFFF", "Blue and red horizontal halves with central white rectangle and emblem."),
    ("Holy See", "Country", "Europe", "Vatican City", "Euro (EUR)", "Italian, Latin", "1:1", 41.90, 12.45, "#FFE000", "#FFFFFF", "#D4AF37", "Vertical yellow and white halves with crossed keys and papal tiara."),
    ("Honduras", "Country", "North America", "Tegucigalpa", "Lempira (HNL)", "Spanish", "1:2", 15.20, -86.24, "#0073CF", "#FFFFFF", "#0073CF", "Turquoise-blue and white horizontal stripes with five central stars."),
    ("Hungary", "Country", "Europe", "Budapest", "Forint (HUF)", "Hungarian", "1:2", 47.16, 19.50, "#CD2A3E", "#FFFFFF", "#436F4D", "Horizontal red, white, and green tricolour."),
    ("Iceland", "Country", "Europe", "Reykjavík", "Icelandic króna (ISK)", "Icelandic", "18:25", 64.96, -19.02, "#02529C", "#FFFFFF", "#DC1E35", "Blue field with red Nordic cross bordered in white."),
    ("India", "Country", "Asia", "New Delhi", "Indian rupee (INR)", "Hindi, English (22 scheduled languages)", "2:3", 20.59, 78.96, "#FF9933", "#FFFFFF", "#138808", "Saffron, white, and green bands with navy 24-spoke Ashoka Chakra."),
    ("Indonesia", "Country", "Asia", "Jakarta", "Indonesian rupiah (IDR)", "Indonesian", "2:3", -0.79, 113.92, "#CE1126", "#FFFFFF", "#CE1126", "Sang Saka Merah Putih: red upper and white lower horizontal bands."),
    ("Iran", "Country", "Asia", "Tehran", "Iranian rial (IRR)", "Persian", "4:7", 32.43, 53.69, "#239F40", "#FFFFFF", "#DA0000", "Green, white, and red horizontal bands with stylized emblem and script."),
    ("Iraq", "Country", "Asia", "Baghdad", "Iraqi dinar (IQD)", "Arabic, Kurdish", "2:3", 33.22, 43.68, "#CE1126", "#FFFFFF", "#007A3D", "Horizontal red, white, and black bands with green Kufic inscription."),
    ("Ireland", "Country", "Europe", "Dublin", "Euro (EUR)", "Irish, English", "1:2", 53.14, -7.69, "#169B62", "#FFFFFF", "#FF883E", "Vertical green, white, and orange tricolour."),
    ("Israel", "Country", "Asia", "Jerusalem (disputed)", "New shekel (ILS)", "Hebrew, Arabic", "8:11", 31.05, 34.85, "#FFFFFF", "#0038B8", "#FFFFFF", "White field with two horizontal blue stripes and central Star of David."),
    ("Italy", "Country", "Europe", "Rome", "Euro (EUR)", "Italian", "2:3", 41.87, 12.57, "#009246", "#FFFFFF", "#CE2B37", "Vertical green, white, and red tricolour."),
    ("Jamaica", "Country", "North America", "Kingston", "Jamaican dollar (JMD)", "English", "1:2", 18.11, -77.30, "#009B3A", "#FED100", "#000000", "Gold saltire dividing green and black triangles."),
    ("Japan", "Country", "Asia", "Tokyo", "Japanese yen (JPY)", "Japanese (national)", "2:3", 36.20, 138.25, "#FFFFFF", "#BC002D", "#FFFFFF", "Hinomaru crimson disc centered on a white field."),
    ("Jordan", "Country", "Asia", "Amman", "Jordanian dinar (JOD)", "Arabic", "1:2", 30.59, 36.24, "#000000", "#FFFFFF", "#007A3D", "Black, white, and green bands with red hoist chevron and white star."),
    ("Kazakhstan", "Country", "Asia", "Astana", "Tenge (KZT)", "Kazakh, Russian", "1:2", 48.02, 66.92, "#00AFCA", "#FEC50C", "#00AFCA", "Sky-blue field with golden sun, steppe eagle, and ornamental border."),
    ("Kenya", "Country", "Africa", "Nairobi", "Kenyan shilling (KES)", "English, Swahili", "2:3", -0.02, 37.91, "#006600", "#BB0000", "#000000", "Black, red, and green bands with white fimbriation and Maasai shield."),
    ("Kiribati", "Country", "Oceania", "South Tarawa", "Australian dollar (AUD); Kiribati dollar", "English, Gilbertese", "1:2", 1.87, -157.36, "#CE1126", "#003F87", "#FCD116", "Rising sun and frigatebird over blue-and-white waves on red field."),
    ("Korea, North", "Country", "Asia", "Pyongyang", "North Korean won (KPW)", "Korean", "1:2", 40.34, 127.51, "#024FA2", "#ED1C27", "#FFFFFF", "Blue, white, and red horizontal stripes with red star in white disc."),
    ("Korea, South", "Country", "Asia", "Seoul", "South Korean won (KRW)", "Korean", "2:3", 35.91, 127.77, "#FFFFFF", "#0047A0", "#CD2E3A", "Taegeukgeuk: red-and-blue taegeuk on white field with four trigrams."),
    ("Kuwait", "Country", "Asia", "Kuwait City", "Kuwaiti dinar (KWD)", "Arabic", "1:2", 29.31, 47.48, "#007A3D", "#FFFFFF", "#CE1126", "Green, white, and red horizontal bands with black hoist trapezoid."),
    ("Kyrgyzstan", "Country", "Asia", "Bishkek", "Som (KGS)", "Kyrgyz, Russian", "3:5", 41.20, 74.77, "#E8112D", "#FFEF00", "#E8112D", "Red field with golden 40-ray sun and stylized tunduk lattice."),
    ("Laos", "Country", "Asia", "Vientiane", "Kip (LAK)", "Lao", "2:3", 19.86, 102.50, "#CE1126", "#002868", "#FFFFFF", "Red, wider blue, and red horizontal stripes with centered white disc."),
    ("Latvia", "Country", "Europe", "Riga", "Euro (EUR)", "Latvian", "1:2", 56.88, 24.60, "#9E3039", "#FFFFFF", "#9E3039", "Carmine-white-carmine horizontal bands with narrow central white stripe."),
    ("Lebanon", "Country", "Asia", "Beirut", "Lebanese pound (LBP)", "Arabic", "2:3", 33.85, 35.86, "#ED1C24", "#FFFFFF", "#00A651", "Red, wider white, and red horizontal stripes with green cedar tree."),
    ("Lesotho", "Country", "Africa", "Maseru", "Loti (LSL); South African rand (ZAR)", "Sesotho, English", "2:3", -29.61, 28.23, "#00209F", "#FFFFFF", "#009543", "Blue, white, and green horizontal stripes with black mokorotlo hat."),
    ("Liberia", "Country", "Africa", "Monrovia", "Liberian dollar (LRD)", "English", "10:19", 6.43, -9.43, "#BF0A30", "#FFFFFF", "#002868", "Eleven red and white stripes with blue canton and single white star."),
    ("Libya", "Country", "Africa", "Tripoli", "Libyan dinar (LYD)", "Arabic", "1:2", 26.34, 17.23, "#239E46", "#000000", "#E70013", "Red, black, and green horizontal bands with white crescent and star."),
    ("Liechtenstein", "Country", "Europe", "Vaduz", "Swiss franc (CHF)", "German", "3:5", 47.17, 9.56, "#002B7F", "#CE1126", "#FFD83D", "Blue and red horizontal halves with gold princely crown in hoist."),
    ("Lithuania", "Country", "Europe", "Vilnius", "Euro (EUR)", "Lithuanian", "3:5", 55.17, 23.88, "#FDB913", "#006A44", "#C1272D", "Horizontal yellow, green, and red tricolour."),
    ("Luxembourg", "Country", "Europe", "Luxembourg", "Euro (EUR)", "Luxembourgish, French, German", "3:5", 49.82, 6.13, "#EA1E38", "#FFFFFF", "#51ADDA", "Horizontal red, white, and light-blue tricolour."),
    ("Madagascar", "Country", "Africa", "Antananarivo", "Malagasy ariary (MGA)", "Malagasy, French", "2:3", -18.77, 46.87, "#FFFFFF", "#FC3D32", "#007E3A", "White hoist band beside red and green horizontal fly bands."),
    ("Malawi", "Country", "Africa", "Lilongwe", "Malawian kwacha (MWK)", "English, Chichewa", "2:3", -13.25, 34.30, "#000000", "#CE1126", "#339E35", "Black, red, and green horizontal bands with rising red sun."),
    ("Malaysia", "Country", "Asia", "Kuala Lumpur", "Malaysian ringgit (MYR)", "Malay", "1:2", 4.21, 101.98, "#CC0001", "#FFFFFF", "#010066", "Jalur Gemilang: 14 red and white stripes with blue canton, crescent, and star."),
    ("Maldives", "Country", "Asia", "Malé", "Rufiyaa (MVR)", "Dhivehi", "2:3", 3.20, 73.22, "#D21034", "#007E3A", "#FFFFFF", "Red field with central green rectangle and vertical white crescent."),
    ("Mali", "Country", "Africa", "Bamako", "West African CFA franc (XOF)", "French", "2:3", 17.57, -4.00, "#14B53A", "#FCD116", "#CE1126", "Vertical green, gold, and red tricolour."),
    ("Malta", "Country", "Europe", "Valletta", "Euro (EUR)", "Maltese, English", "2:3", 35.94, 14.38, "#FFFFFF", "#CF142B", "#FFFFFF", "White and red vertical halves with George Cross in upper-left canton."),
    ("Marshall Islands", "Country", "Oceania", "Majuro", "US dollar (USD)", "Marshallese, English", "10:19", 7.13, 171.18, "#003893", "#DD7500", "#FFFFFF", "Blue field with orange and white diagonal bands and 24-point star."),
    ("Mauritania", "Country", "Africa", "Nouakchott", "Ouguiya (MRU)", "Arabic", "2:3", 21.01, -10.94, "#00A95C", "#FFD100", "#D01C1F", "Green field with gold crescent and star framed by red top and bottom bars."),
    ("Mauritius", "Country", "Africa", "Port Louis", "Mauritian rupee (MUR)", "English, French (de facto)", "2:3", -20.35, 57.55, "#EA2839", "#1A206D", "#FFD500", "Four horizontal stripes of red, blue, yellow, and green."),
    ("Mexico", "Country", "North America", "Mexico City", "Mexican peso (MXN)", "None federal (Spanish de facto)", "4:7", 23.63, -102.55, "#006847", "#FFFFFF", "#CE1126", "Green, white, and red vertical tricolour with central coat of arms."),
    ("Micronesia", "Country", "Oceania", "Palikir", "US dollar (USD)", "English", "10:19", 7.43, 150.55, "#75B2DD", "#FFFFFF", "#75B2DD", "Light blue field with four white five-pointed stars in diamond pattern."),
    ("Moldova", "Country", "Europe", "Chișinău", "Moldovan leu (MDL)", "Romanian", "1:2", 47.41, 28.37, "#003DA5", "#FFD100", "#CC092F", "Vertical blue, yellow, and red tricolour with central coat of arms."),
    ("Monaco", "Country", "Europe", "Monaco", "Euro (EUR)", "French", "4:5", 43.74, 7.42, "#CE1126", "#FFFFFF", "#CE1126", "Red and white horizontal bicolour."),
    ("Mongolia", "Country", "Asia", "Ulaanbaatar", "Tögrög (MNT)", "Mongolian", "1:2", 46.86, 103.85, "#C4272F", "#015197", "#F9CF02", "Red-blue-red vertical bands with yellow Soyombo symbol on hoist."),
    ("Montenegro", "Country", "Europe", "Podgorica", "Euro (EUR)", "Montenegrin", "1:2", 42.71, 19.37, "#C40308", "#D3AF37", "#C40308", "Red field with gold border and double-headed eagle coat of arms."),
    ("Morocco", "Country", "Africa", "Rabat", "Moroccan dirham (MAD)", "Arabic, Tamazight", "2:3", 31.79, -7.09, "#C1272D", "#006233", "#C1272D", "Red field with centered five-pointed green pentagram outline."),
    ("Mozambique", "Country", "Africa", "Maputo", "Metical (MZN)", "Portuguese", "2:3", -18.67, 35.53, "#007168", "#000000", "#FCE100", "Green, black, and yellow horizontal stripes with red triangle and emblem."),
    ("Myanmar", "Country", "Asia", "Naypyidaw", "Kyat (MMK)", "Burmese", "2:3", 21.92, 95.96, "#FECB00", "#34B233", "#EA2839", "Yellow, green, and red horizontal stripes with large central white star."),
    ("Namibia", "Country", "Africa", "Windhoek", "Namibian dollar (NAD); South African rand (ZAR)", "English", "2:3", -22.96, 18.49, "#003580", "#D21034", "#009543", "Blue and green triangles separated by red band fimbriated in white with sun."),
    ("Nauru", "Country", "Oceania", "Yaren (de facto)", "Australian dollar (AUD)", "Nauruan, English", "1:2", -0.52, 166.93, "#002B7F", "#FFC61E", "#FFFFFF", "Royal blue field with thin gold stripe and 12-point white star below."),
    ("Nepal", "Country", "Asia", "Kathmandu", "Nepalese rupee (NPR)", "Nepali", "4:3", 28.39, 84.12, "#DC143C", "#003893", "#FFFFFF", "Double-pennant crimson silhouette with blue border, moon, and sun."),
    ("Netherlands", "Country", "Europe", "Amsterdam (seat of government: The Hague)", "Euro (EUR)", "Dutch", "2:3", 52.13, 5.29, "#AE1C28", "#FFFFFF", "#21468B", "Horizontal red, white, and blue tricolour."),
    ("New Zealand", "Country", "Oceania", "Wellington", "New Zealand dollar (NZD)", "English, Māori, NZ Sign Language", "1:2", -40.90, 174.89, "#00247D", "#FFFFFF", "#CC142B", "Royal blue ensign with Union Jack and four red stars with white borders."),
    ("Nicaragua", "Country", "North America", "Managua", "Córdoba (NIO)", "Spanish", "3:5", 12.87, -85.21, "#0067C6", "#FFFFFF", "#0067C6", "Blue and white horizontal stripes with central triangle coat of arms."),
    ("Niger", "Country", "Africa", "Niamey", "West African CFA franc (XOF)", "French", "6:7", 17.61, 8.08, "#E05206", "#FFFFFF", "#0DB02B", "Orange, white, and green horizontal bands with central orange disc."),
    ("Nigeria", "Country", "Africa", "Abuja", "Naira (NGN)", "English", "1:2", 9.08, 8.68, "#008751", "#FFFFFF", "#008751", "Vertical green-white-green tricolour."),
    ("North Macedonia", "Country", "Europe", "Skopje", "Denar (MKD)", "Macedonian", "1:2", 41.61, 21.75, "#D20000", "#FFE600", "#D20000", "Red field with central golden sun and eight radiating rays."),
    ("Norway", "Country", "Europe", "Oslo", "Norwegian krone (NOK)", "Norwegian (Bokmål, Nynorsk)", "8:11", 60.47, 8.47, "#BA0C2F", "#00205B", "#FFFFFF", "Red field with navy Nordic cross fimbriated in white."),
    ("Oman", "Country", "Asia", "Muscat", "Omani rial (OMR)", "Arabic", "1:2", 21.47, 55.98, "#FFFFFF", "#DB161B", "#008000", "White, red, and green horizontal stripes with red hoist band and emblem."),
    ("Pakistan", "Country", "Asia", "Islamabad", "Pakistani rupee (PKR)", "Urdu, English", "2:3", 30.38, 69.35, "#01411C", "#FFFFFF", "#01411C", "Dark green field with white hoist stripe, crescent, and five-point star."),
    ("Palau", "Country", "Oceania", "Ngerulmud", "US dollar (USD)", "Palauan, English", "3:5", 7.51, 134.58, "#4AADD6", "#FFDE00", "#4AADD6", "Light blue field with slightly hoist-offset golden full moon disc."),
    ("Palestine", "Country", "Asia", "Jerusalem / Ramallah", "Israeli new shekel (ILS); Jordanian dinar (JOD)", "Arabic", "1:2", 31.95, 35.23, "#000000", "#FFFFFF", "#007A3D", "Black, white, and green horizontal stripes with red hoist triangle."),
    ("Panama", "Country", "North America", "Panama City", "Balboa (PAB); US dollar (USD)", "Spanish", "2:3", 8.54, -80.78, "#FFFFFF", "#D21034", "#005293", "Quartered white and red/blue panels with blue and red five-point stars."),
    ("Papua New Guinea", "Country", "Oceania", "Port Moresby", "Kina (PGK)", "English, Tok Pisin, Hiri Motu", "3:4", -6.31, 143.96, "#000000", "#CE1126", "#FCD116", "Diagonally divided black and red field with Raggiana bird and Southern Cross."),
    ("Paraguay", "Country", "South America", "Asunción", "Guaraní (PYG)", "Spanish, Guaraní", "3:5", -23.44, -58.44, "#D52B1E", "#FFFFFF", "#0038A8", "Red, white, and blue horizontal stripes with distinct obverse and reverse seals."),
    ("Peru", "Country", "South America", "Lima", "Sol (PEN)", "Spanish, Quechua, Aymara", "2:3", -9.19, -75.02, "#D91023", "#FFFFFF", "#D91023", "Vertical red-white-red bands."),
    ("Philippines", "Country", "Asia", "Manila", "Philippine peso (PHP)", "Filipino, English", "1:2", 12.88, 121.77, "#0038A8", "#CE1126", "#FCD116", "Blue and red horizontal halves with white hoist triangle, sun, and three stars."),
    ("Poland", "Country", "Europe", "Warsaw", "Złoty (PLN)", "Polish", "5:8", 51.92, 19.15, "#FFFFFF", "#DC143C", "#FFFFFF", "Equal horizontal white upper and crimson lower bands."),
    ("Portugal", "Country", "Europe", "Lisbon", "Euro (EUR)", "Portuguese", "2:3", 39.40, -8.22, "#006600", "#FF0000", "#FFCC00", "Green hoist and red fly with armillary sphere and Portuguese shield."),
    ("Qatar", "Country", "Asia", "Doha", "Qatari riyal (QAR)", "Arabic", "11:28", 25.35, 51.18, "#8D1B3D", "#FFFFFF", "#8D1B3D", "White hoist band with nine-point serrated edge beside maroon field."),
    ("Romania", "Country", "Europe", "Bucharest", "Romanian leu (RON)", "Romanian", "2:3", 45.94, 24.97, "#002B7F", "#FCD116", "#CE1126", "Vertical blue, gold, and red tricolour."),
    ("Russia", "Country", "Europe", "Moscow", "Russian ruble (RUB)", "Russian", "2:3", 61.52, 105.32, "#FFFFFF", "#0039A6", "#D52B1E", "Horizontal white, blue, and red tricolour."),
    ("Rwanda", "Country", "Africa", "Kigali", "Rwandan franc (RWF)", "Kinyarwanda, English, French", "2:3", -1.94, 29.87, "#00A1DE", "#FAD201", "#20603D", "Blue, yellow, and green horizontal bands with 24-ray golden sun."),
    ("Saint Kitts and Nevis", "Country", "North America", "Basseterre", "East Caribbean dollar (XCD)", "English", "2:3", 17.36, -62.78, "#009E49", "#CE1126", "#FCD116", "Green and red triangles separated by black band with two white stars."),
    ("Saint Lucia", "Country", "North America", "Castries", "East Caribbean dollar (XCD)", "English", "1:2", 13.91, -60.98, "#66CCFF", "#000000", "#FCD116", "Cerulean blue field with central gold and black-edged white triangle."),
    ("Saint Vincent and the Grenadines", "Country", "North America", "Kingstown", "East Caribbean dollar (XCD)", "English", "2:3", 12.98, -61.29, "#0072C6", "#FCD116", "#009E60", "Blue, gold, and green vertical bands with three green diamonds in V."),
    ("Samoa", "Country", "Oceania", "Apia", "Tālā (WST)", "Samoan, English", "1:2", -13.76, -172.10, "#CE1126", "#002B7F", "#FFFFFF", "Red field with blue canton bearing five white stars of the Southern Cross."),
    ("San Marino", "Country", "Europe", "San Marino", "Euro (EUR)", "Italian", "3:4", 43.94, 12.46, "#FFFFFF", "#5EB6E4", "#FFFFFF", "White and light-blue horizontal bands with central coat of arms."),
    ("São Tomé and Príncipe", "Country", "Africa", "São Tomé", "Dobra (STN)", "Portuguese", "1:2", 0.19, 6.61, "#12AD2B", "#FFCE00", "#D21034", "Green, wider yellow, and green stripes with red triangle and two black stars."),
    ("Saudi Arabia", "Country", "Asia", "Riyadh", "Saudi riyal (SAR)", "Arabic", "2:3", 23.89, 45.08, "#006C35", "#FFFFFF", "#006C35", "Green field with white thuluth inscription and horizontal saber below."),
    ("Senegal", "Country", "Africa", "Dakar", "West African CFA franc (XOF)", "French", "2:3", 14.50, -14.45, "#00853F", "#FDEF42", "#E31B23", "Vertical green, yellow, and red tricolour with centered green star."),
    ("Serbia", "Country", "Europe", "Belgrade", "Serbian dinar (RSD)", "Serbian", "2:3", 44.02, 21.01, "#C6363C", "#0C4076", "#FFFFFF", "Horizontal red, blue, and white tricolour with coat of arms."),
    ("Seychelles", "Country", "Africa", "Victoria", "Seychellois rupee (SCR)", "Seychellois Creole, English, French", "1:2", -4.68, 55.49, "#003F87", "#FCD116", "#D62828", "Five radiating bands of blue, yellow, red, white, and green from hoist."),
    ("Sierra Leone", "Country", "Africa", "Freetown", "Leone (SLE)", "English", "2:3", 8.46, -11.78, "#1EB53A", "#FFFFFF", "#0072C6", "Horizontal green, white, and light-blue bands."),
    ("Singapore", "Country", "Asia", "Singapore", "Singapore dollar (SGD)", "Malay, English, Mandarin, Tamil", "2:3", 1.35, 103.82, "#EF3340", "#FFFFFF", "#EF3340", "Red upper and white lower halves with white crescent and five stars."),
    ("Slovakia", "Country", "Europe", "Bratislava", "Euro (EUR)", "Slovak", "2:3", 48.67, 19.70, "#FFFFFF", "#0B4EA2", "#EE1C25", "White, blue, and red horizontal bands with coat of arms on hoist."),
    ("Slovenia", "Country", "Europe", "Ljubljana", "Euro (EUR)", "Slovenian", "1:2", 46.15, 14.99, "#FFFFFF", "#005DA4", "#ED1C24", "White, blue, and red horizontal bands with Triglav coat of arms."),
    ("Solomon Islands", "Country", "Oceania", "Honiara", "Solomon Islands dollar (SBD)", "English", "1:2", -9.65, 160.16, "#0051BA", "#215B33", "#FCD116", "Blue and green triangles divided by gold band with five white stars."),
    ("Somalia", "Country", "Africa", "Mogadishu", "Somali shilling (SOS)", "Somali, Arabic", "2:3", 5.15, 46.20, "#4189DD", "#FFFFFF", "#4189DD", "United Nations blue field with centered five-pointed white star."),
    ("South Africa", "Country", "Africa", "Pretoria (exec.); Cape Town (leg.); Bloemfontein (jud.)", "South African rand (ZAR)", "12 official languages (incl. Zulu, Xhosa, Afrikaans, English)", "2:3", -30.56, 22.94, "#007749", "#E03C31", "#001489", "Converging Y-shaped band uniting green, black, gold, white, red, and blue."),
    ("South Sudan", "Country", "Africa", "Juba", "South Sudanese pound (SSP)", "English", "1:2", 6.88, 31.31, "#000000", "#DA121A", "#0F47AF", "Black, red, and green horizontal bands with blue hoist triangle and gold star."),
    ("Spain", "Country", "Europe", "Madrid", "Euro (EUR)", "Spanish", "2:3", 40.46, -3.75, "#AA151B", "#F1BF00", "#AA151B", "Red-yellow-red horizontal bands with coat of arms."),
    ("Sri Lanka", "Country", "Asia", "Sri Jayawardenepura Kotte", "Sri Lankan rupee (LKR)", "Sinhala, Tamil", "1:2", 7.87, 80.77, "#8D153A", "#FFBE29", "#EB7400", "Maroon panel with golden lion and sword beside green and orange bands."),
    ("Sudan", "Country", "Africa", "Khartoum", "Sudanese pound (SDG)", "Arabic, English", "1:2", 12.86, 30.22, "#D21034", "#FFFFFF", "#007229", "Red, white, and black horizontal stripes with green hoist triangle."),
    ("Suriname", "Country", "South America", "Paramaribo", "Surinamese dollar (SRD)", "Dutch", "2:3", 3.92, -56.03, "#377E3F", "#FFFFFF", "#B40A2D", "Green, white, wider red, white, and green stripes with central gold star."),
    ("Sweden", "Country", "Europe", "Stockholm", "Swedish krona (SEK)", "Swedish", "5:8", 60.13, 18.64, "#005293", "#FECB00", "#005293", "Nordic cross shifted toward the hoist on blue field."),
    ("Switzerland", "Country", "Europe", "Bern (de facto)", "Swiss franc (CHF)", "German, French, Italian, Romansh", "1:1", 46.82, 8.23, "#D52B1E", "#FFFFFF", "#D52B1E", "Square red field with centered white Greek cross."),
    ("Syria", "Country", "Asia", "Damascus", "Syrian pound (SYP)", "Arabic", "2:3", 34.80, 38.99, "#007A3D", "#FFFFFF", "#000000", "Green, white, and black horizontal bands with three red stars."),
    ("Tajikistan", "Country", "Asia", "Dushanbe", "Somoni (TJS)", "Tajik", "1:2", 38.86, 71.28, "#CC0000", "#FFFFFF", "#F8C300", "Red, wider white, and green horizontal stripes with crown and seven stars."),
    ("Tanzania", "Country", "Africa", "Dodoma", "Tanzanian shilling (TZS)", "Swahili, English", "2:3", -6.37, 34.89, "#1EB53A", "#00A3DD", "#FCD116", "Green and sky-blue triangles divided by black band fimbriated in gold."),
    ("Thailand", "Country", "Asia", "Bangkok", "Baht (THB)", "Thai", "2:3", 15.87, 100.99, "#2D2A4A", "#A51931", "#FFFFFF", "Trairanga: five horizontal stripes of red, white, wider blue, white, red."),
    ("Timor-Leste", "Country", "Asia", "Dili", "US dollar (USD)", "Tetum, Portuguese", "1:2", -8.87, 125.73, "#DA291C", "#FFC72C", "#000000", "Red field with black and yellow hoist triangles and white star."),
    ("Togo", "Country", "Africa", "Lomé", "West African CFA franc (XOF)", "French", "2:3", 8.62, 0.82, "#006A4E", "#FFCE00", "#D21034", "Five green and yellow horizontal stripes with red canton and white star."),
    ("Tonga", "Country", "Oceania", "Nukuʻalofa", "Paʻanga (TOP)", "Tongan, English", "1:2", -21.18, -175.20, "#C10000", "#FFFFFF", "#C10000", "Red field with white canton bearing a red cross."),
    ("Trinidad and Tobago", "Country", "North America", "Port of Spain", "Trinidad and Tobago dollar (TTD)", "English", "3:5", 10.69, -61.22, "#DA1A35", "#FFFFFF", "#000000", "Red field with white-bordered black diagonal band from upper hoist."),
    ("Tunisia", "Country", "Africa", "Tunis", "Tunisian dinar (TND)", "Arabic", "2:3", 33.89, 9.54, "#E70013", "#FFFFFF", "#E70013", "Red field with central white disc containing red crescent and star."),
    ("Turkey", "Country", "Asia", "Ankara", "Turkish lira (TRY)", "Turkish", "2:3", 38.96, 35.24, "#E30A17", "#FFFFFF", "#E30A17", "Ay Yıldız: red field with white crescent and five-pointed star."),
    ("Turkmenistan", "Country", "Asia", "Ashgabat", "Manat (TMT)", "Turkmen", "2:3", 38.97, 59.56, "#00843D", "#D22630", "#FFFFFF", "Green field with red vertical stripe, five carpet guls, crescent, and stars."),
    ("Tuvalu", "Country", "Oceania", "Funafuti", "Australian dollar (AUD); Tuvaluan dollar", "Tuvaluan, English", "1:2", -7.11, 177.65, "#5B92E5", "#FFFFFF", "#FFCE00", "Light blue ensign with Union Jack and nine gold stars."),
    ("Uganda", "Country", "Africa", "Kampala", "Ugandan shilling (UGX)", "English, Swahili", "2:3", 1.37, 32.29, "#000000", "#FCDC04", "#D90000", "Six black, gold, and red horizontal stripes with central crested crane."),
    ("Ukraine", "Country", "Europe", "Kyiv", "Hryvnia (UAH)", "Ukrainian", "2:3", 48.38, 31.17, "#0057B7", "#FFD700", "#0057B7", "Equal horizontal blue upper and yellow lower bands."),
    ("United Arab Emirates", "Country", "Asia", "Abu Dhabi", "UAE dirham (AED)", "Arabic", "1:2", 23.42, 53.85, "#00732F", "#FFFFFF", "#000000", "Green, white, and black horizontal stripes with red hoist bar."),
    ("United Kingdom", "Country", "Europe", "London", "Pound sterling (GBP)", "English (de facto; Welsh, Gaelic regional)", "1:2", 55.38, -3.44, "#012169", "#FFFFFF", "#C8102E", "Union Jack combining crosses of St. George, St. Andrew, and St. Patrick."),
    ("United States", "Country", "North America", "Washington, D.C.", "US dollar (USD)", "None federal (English de facto)", "10:19", 37.09, -95.71, "#B22234", "#3C3B6E", "#FFFFFF", "Thirteen red and white stripes with blue canton and fifty white stars."),
    ("Uruguay", "Country", "South America", "Montevideo", "Uruguayan peso (UYU)", "Spanish", "2:3", -32.52, -55.77, "#FFFFFF", "#0038A8", "#FCD116", "Nine white and blue horizontal stripes with Sun of May in white canton."),
    ("Uzbekistan", "Country", "Asia", "Tashkent", "Uzbekistani soʻm (UZS)", "Uzbek", "1:2", 41.38, 64.59, "#0099B5", "#FFFFFF", "#1EB53A", "Blue, white, and green horizontal bands with red fimbriations, crescent, and stars."),
    ("Vanuatu", "Country", "Oceania", "Port Vila", "Vatu (VUV)", "Bislama, English, French", "3:5", -15.38, 166.96, "#D21034", "#009543", "#000000", "Red and green panels separated by black-edged yellow Y with boar tusk."),
    ("Venezuela", "Country", "South America", "Caracas", "Bolívar (VES)", "Spanish", "2:3", 6.42, -66.59, "#FCE116", "#0033A0", "#EF3340", "Yellow, blue, and red horizontal bands with arc of eight white stars."),
    ("Vietnam", "Country", "Asia", "Hanoi", "Đồng (VND)", "Vietnamese", "2:3", 14.06, 108.28, "#DA251D", "#FFFF00", "#DA251D", "Red field with centered five-pointed golden star."),
    ("Yemen", "Country", "Asia", "Sana'a", "Yemeni rial (YER)", "Arabic", "2:3", 15.55, 48.52, "#CE1126", "#FFFFFF", "#000000", "Horizontal red, white, and black tricolour."),
    ("Zambia", "Country", "Africa", "Lusaka", "Zambian kwacha (ZMW)", "English", "2:3", -13.13, 27.85, "#198A00", "#DE2010", "#EF7D00", "Green field with red, black, and orange vertical stripes and fish eagle."),
    ("Zimbabwe", "Country", "Africa", "Harare", "Zimbabwe gold (ZWG)", "16 official languages (incl. English, Shona, Ndebele)", "1:2", -19.02, 29.15, "#006400", "#FFD200", "#D40000", "Seven green, gold, red, and black stripes with white triangle and Zimbabwe bird."),
    ("Scotland", "Subnational", "Europe", "Edinburgh", "Pound sterling (GBP)", "English, Scots, Scottish Gaelic", "3:5", 56.49, -4.20, "#005EB8", "#FFFFFF", "#005EB8", "Saltire diagonal white cross on azure field."),
    ("Bavaria", "Subnational", "Europe", "Munich", "Euro (EUR)", "German", "3:5", 48.79, 11.49, "#FFFFFF", "#00AEEF", "#FFFFFF", "White and light-blue horizontal bands."),
    ("California", "Subnational", "North America", "Sacramento", "US dollar (USD)", "English", "2:3", 36.78, -119.42, "#FFFFFF", "#B71234", "#6E472B", "White field with grizzly bear, red star, and bottom stripe."),
    ("Texas", "Subnational", "North America", "Austin", "US dollar (USD)", "English", "2:3", 31.97, -99.90, "#002868", "#BF0A30", "#FFFFFF", "Blue hoist bar with white star beside white and red stripes."),
    ("Catalonia", "Subnational", "Europe", "Barcelona", "Euro (EUR)", "Catalan, Spanish, Occitan", "2:3", 41.59, 1.52, "#FCDD09", "#DA121A", "#FCDD09", "Senyera gold field with four horizontal red stripes."),
    ("Quebec (Patriote)", "Subnational", "North America", "Quebec City", "Canadian dollar (CAD)", "French", "2:3", 52.94, -73.55, "#009A49", "#FFFFFF", "#E4002B", "1837–1838 green, white, and red horizontal banner."),
    ("Greenland", "Territory", "North America", "Nuuk", "Danish krone (DKK)", "Kalaallisut", "2:3", 71.71, -42.60, "#FFFFFF", "#D00C33", "#FFFFFF", "White and red horizontal bands with offset two-tone circle."),
    ("Faroe Islands", "Territory", "Europe", "Tórshavn", "Faroese króna; Danish krone (DKK)", "Faroese, Danish", "8:11", 61.89, -6.91, "#FFFFFF", "#0065BD", "#ED2939", "White field with blue cross and red inner cross."),
    ("Puerto Rico", "Territory", "North America", "San Juan", "US dollar (USD)", "Spanish, English", "2:3", 18.22, -66.59, "#ED0000", "#FFFFFF", "#0050A0", "Red and white stripes with blue hoist triangle and star."),
    ("Kingdom of Prussia (1892)", "Historical", "Europe", "Berlin", "Goldmark (historical)", "German", "2:3", 52.52, 13.40, "#000000", "#FFFFFF", "#000000", "Black-white-black horizontal stripes with Prussian eagle."),
    ("Gran Colombia", "Historical", "South America", "Bogotá", "Peso / Real (historical)", "Spanish", "2:3", 4.71, -74.07, "#FCD116", "#003893", "#CE1126", "1819–1831 yellow, blue, and red horizontal tricolour."),
    ("German Empire (1871–1918)", "Historical", "Europe", "Berlin", "Goldmark (historical)", "German", "2:3", 52.52, 13.40, "#000000", "#FFFFFF", "#D00C33", "Black, white, and red horizontal tricolour."),
    ("Red Ensign", "Maritime", "Europe", "N/A (Maritime ensign)", "N/A (Maritime ensign)", "N/A (Maritime ensign)", "1:2", 51.50, -0.12, "#C8102E", "#FFFFFF", "#012169", "Red maritime ensign with canton flag."),
    ("White Ensign", "Maritime", "Europe", "N/A (Maritime ensign)", "N/A (Maritime ensign)", "N/A (Maritime ensign)", "1:2", 50.80, -1.11, "#FFFFFF", "#C8102E", "#012169", "St. George cross with Union Jack in canton."),
    ("European Union", "Organization", "Europe", "Brussels (seat)", "Euro (EUR) across eurozone members", "24 official EU languages", "2:3", 50.85, 4.35, "#003399", "#FFCC00", "#003399", "Circle of twelve gold five-pointed stars on blue field."),
    ("United Nations", "Organization", "Global", "New York (HQ)", "UN administrative budget (USD)", "Arabic, Chinese, English, French, Russian, Spanish", "2:3", 40.75, -73.97, "#4B92DB", "#FFFFFF", "#4B92DB", "UN blue field with white polar map and olive branches."),
    ("NATO", "Organization", "Global", "Brussels (HQ)", "NATO common funded (EUR)", "English, French", "2:3", 50.88, 4.42, "#004990", "#FFFFFF", "#004990", "Dark blue field with white four-point compass star and ring."),
]

def infer_subsets(name, region, sym, cat):
    subs = []
    r_map = {
        "Europe": "Europe",
        "Asia": "Asia",
        "North America": "Americas",
        "South America": "Americas",
        "Africa": "Africa",
        "Oceania": "Oceania",
    }
    if region in r_map:
        subs.append(r_map[region])
    txt = f"{name} {sym}".lower()
    if "tricolour" in txt or "vertical" in txt or "horizontal" in txt:
        subs.append("Tricolour")
    if "bicolour" in txt or "halves" in txt:
        subs.append("Bicolour")
    if "cross" in txt or "saltire" in txt:
        subs.append("Cross")
    if "nordic cross" in txt:
        subs.append("Nordic")
    if "star" in txt or "sun" in txt or "moon" in txt or "crescent" in txt or "celestial" in txt:
        subs.append("Celestial")
    if "stripe" in txt or "stripes" in txt or "bands" in txt:
        subs.append("Stripes")
    if "canton" in txt or "ensign" in txt:
        subs.append("Canton")
    if cat == "Territory" or region == "Oceania" or any(k in txt for k in ("island", "islands", "maldives", "sri lanka", "cyprus", "cabo verde", "são tomé", "bahrain", "singapore", "monaco", "malta")):
        subs.append("Island")
    return list(dict.fromkeys(subs or [region or "Global"]))

def unpack_flag_row(row, idx):
    t = list(row) if isinstance(row, (list, tuple)) else []
    name = str(t[0] if len(t) > 0 else f"Flag {idx}").strip()
    cat = str(t[1] if len(t) > 1 else "Country").strip()
    reg = str(t[2] if len(t) > 2 else "Europe").strip()
    cap = str(t[3] if len(t) > 3 else "Unconfirmed across sources").strip()
    cur = str(t[4] if len(t) > 4 else "Unconfirmed across sources").strip()
    lang = str(t[5] if len(t) > 5 else "Unconfirmed across sources").strip()
    ratio = str(t[6] if len(t) > 6 else "2:3").strip()
    try:
        lat = float(t[7]) if len(t) > 7 else 20.0
    except Exception:
        lat = 20.0
    try:
        lon = float(t[8]) if len(t) > 8 else 10.0
    except Exception:
        lon = 10.0
    h1 = str(t[9] if len(t) > 9 and t[9] else "#002B7F").strip()
    h2 = str(t[10] if len(t) > 10 and t[10] else "#FCD116").strip()
    h3 = str(t[11] if len(t) > 11 and t[11] else "#CE1126").strip()
    sym = str(t[12] if len(t) > 12 and t[12] else "Flag emblem and color field.").strip()
    return name, cat, reg, cap, cur, lang, ratio, lat, lon, h1, h2, h3, sym

entries = []
seen = set()
for idx, row in enumerate(RAW_FLAGS, start=1):
    name, cat, reg, cap, cur, lang, ratio, lat, lon, h1, h2, h3, sym = unpack_flag_row(row, idx)
    k = name.lower()
    if not name or k in seen:
        continue
    seen.add(k)
    entries.append({
        "id": idx,
        "name": name,
        "category": cat,
        "region": reg,
        "capital": cap,
        "currency": cur,
        "languages": lang,
        "ratio": ratio,
        "lat": lat,
        "lon": lon,
        "subsets": infer_subsets(name, reg, sym, cat),
        "colors": [
            {"hue": "Primary", "hex": h1, "pct": 52},
            {"hue": "Secondary", "hex": h2, "pct": 30},
            {"hue": "Accent", "hex": h3, "pct": 18},
        ],
        "symbol": sym,
        "sources": "Wikipedia • Wikimedia Commons • CIA World Factbook • Government / UN records (multi-source confirmed)"
    })

if pack_path.exists():
    try:
        raw = json.loads(pack_path.read_text(encoding="utf-8"))
        items = raw if isinstance(raw, list) else next((v for v in raw.values() if isinstance(v, list)), [])
        for idx, it in enumerate(items, start=500):
            if not isinstance(it, dict):
                continue
            nm = str(it.get("name") or "").strip()
            if not nm or "Banner #" in nm or nm.lower() in seen:
                continue
            seen.add(nm.lower())
            reg = str(it.get("region") or it.get("continent") or "Europe").strip()
            cat = str(it.get("category") or "Country").strip()
            sym = str(it.get("symbol") or "Flag color composition.").strip()
            subs = it.get("subsets") if isinstance(it.get("subsets"), list) and it.get("subsets") else infer_subsets(nm, reg, sym, cat)
            raw_cols = it.get("colors") or []
            cols = [
                {
                    "hue": str(c.get("hue") or c.get("name") or "Color"),
                    "hex": str(c.get("hex") or "#38BDF8"),
                    "pct": max(1, int(c.get("pct") or c.get("percentage") or 25)),
                }
                for c in raw_cols if isinstance(c, dict)
            ] or [{"hue": "Primary", "hex": "#38BDF8", "pct": 100}]
            entries.append({
                "id": it.get("id", idx),
                "name": nm,
                "category": cat,
                "region": reg,
                "capital": str(it.get("capital") or "Unconfirmed across sources"),
                "currency": str(it.get("currency") or "Unconfirmed across sources"),
                "languages": str(it.get("languages") or "Unconfirmed across sources"),
                "ratio": str(it.get("ratio") or "2:3"),
                "lat": float(it.get("lat") or 20.0),
                "lon": float(it.get("lon") or 10.0),
                "subsets": [str(s) for s in subs],
                "colors": cols,
                "symbol": sym,
                "sources": "Wikipedia • Wikimedia Commons • CIA World Factbook (multi-source check)"
            })
    except Exception:
        pass

entries.sort(key=lambda x: x["name"].lower())
dataset_json = json.dumps(entries, ensure_ascii=False)

html = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>VexilloPie</title>
  <style>
    :root {
      --bg: #070d19; --panel: #0e1729; --panel-2: #142038;
      --border: rgba(148, 163, 184, 0.18); --text: #f8fafc; --muted: #94a3b8;
      --accent: #38bdf8; --accent-2: #f59e0b; --ok: #22c55e; --bad: #ef4444;
      --safe-top: env(safe-area-inset-top, 0px); --safe-bot: env(safe-area-inset-bottom, 0px);
    }
    * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
    html, body {
      margin: 0; padding: 0; width: 100%; height: 100dvh; overflow: hidden;
      background: var(--bg); color: var(--text);
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      user-select: none;
    }
    .app {
      width: 100%; height: 100dvh; max-width: 540px; margin: 0 auto;
      padding: calc(var(--safe-top) + 6px) 10px calc(var(--safe-bot) + 6px);
      display: grid; grid-template-rows: auto auto 1fr auto; gap: 5px; overflow: hidden;
    }
    .topbar { display: flex; align-items: center; justify-content: space-between; gap: 6px; min-height: 36px; }
    .brand-group, .hud-group { display: flex; align-items: center; gap: 6px; }
    .title { font-weight: 800; font-size: 15px; white-space: nowrap; }
    .icon-btn {
      width: 34px; height: 34px; border-radius: 10px; border: 1px solid var(--border);
      background: var(--panel); color: var(--text); display: inline-flex;
      align-items: center; justify-content: center; font-size: 15px; cursor: pointer; flex-shrink: 0;
    }
    .hud-pill {
      height: 28px; padding: 0 8px; border-radius: 999px; border: 1px solid var(--border);
      background: var(--panel); display: inline-flex; align-items: center; gap: 4px;
      font-size: 12px; font-weight: 700;
    }
    .toast-slot { min-height: 24px; display: flex; align-items: center; }
    .toast {
      width: 100%; padding: 4px 9px; border-radius: 9px; border: 1px solid var(--border);
      background: var(--panel-2); font-size: 11px; font-weight: 600;
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      opacity: 0; transform: translateY(-4px); pointer-events: none;
      transition: opacity 0.16s ease, transform 0.16s ease;
    }
    .toast.show { opacity: 1; transform: translateY(0); pointer-events: auto; }
    .toast.ok { border-color: rgba(34, 197, 94, 0.55); }
    .toast.bad { border-color: rgba(239, 68, 68, 0.6); }
    .toast.info { border-color: rgba(56, 189, 248, 0.5); }
    .toast-close { border: none; background: transparent; color: var(--muted); font-size: 13px; cursor: pointer; padding: 0 2px; }

    .stage {
      background: var(--panel); border: 1px solid var(--border); border-radius: 15px;
      padding: 6px 8px; display: grid; grid-template-rows: auto auto auto 1fr auto;
      gap: 4px; min-height: 0; overflow: hidden;
    }
    .meta-row { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .chip-group { display: flex; align-items: center; gap: 4px; overflow: hidden; }
    .chip {
      height: 22px; padding: 0 7px; border-radius: 7px; border: 1px solid var(--border);
      background: var(--panel-2); color: var(--muted); font-size: 10px; font-weight: 700;
      display: inline-flex; align-items: center; line-height: 1.1; white-space: nowrap;
    }
    .visual-timer { height: 5px; width: 100%; border-radius: 999px; background: rgba(148, 163, 184, 0.16); overflow: hidden; }
    .visual-timer-fill { height: 100%; width: 100%; background: linear-gradient(90deg, var(--accent), var(--accent-2)); transition: width 0.12s linear; }

    .grid-2x2 { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
    .hint-btn {
      height: 28px; border-radius: 9px; border: 1px solid var(--border);
      background: var(--panel-2); color: var(--text); font-size: 11px; font-weight: 700;
      display: inline-flex; align-items: center; justify-content: center; gap: 4px; cursor: pointer;
    }

    .pie-zone {
      display: flex; flex-direction: column; align-items: center; justify-content: center;
      gap: 4px; min-height: 0; overflow: hidden;
    }
    .pie-svg {
      width: min(64vw, 272px); height: min(64vw, 272px); flex-shrink: 0;
      filter: drop-shadow(0 10px 22px rgba(0, 0, 0, 0.5));
    }
    .legend { display: flex; flex-wrap: wrap; justify-content: center; gap: 4px; max-height: 44px; overflow-y: auto; }
    .leg-pill {
      height: 22px; padding: 0 8px; border-radius: 999px; border: 1px solid var(--border);
      background: var(--panel-2); font-size: 10.5px; font-weight: 600;
      display: inline-flex; align-items: center; gap: 4px; white-space: nowrap;
    }
    .swatch { width: 8px; height: 8px; border-radius: 50%; border: 1px solid rgba(255, 255, 255, 0.35); flex-shrink: 0; }

    .choice-btn {
      min-height: 66px; max-height: 75px; padding: 6px 8px; border-radius: 12px;
      border: 1px solid var(--border); background: var(--panel-2); color: var(--text);
      font-size: 12px; font-weight: 700; line-height: 1.2;
      display: flex; flex-direction: column; align-items: center; justify-content: center;
      text-align: center; cursor: pointer; overflow: visible;
    }
    .choice-sub {
      font-size: 10px; font-weight: 500; color: var(--muted); line-height: 1.25;
      margin-top: 3px; white-space: nowrap; overflow: visible; max-width: 100%;
    }
    .choice-btn.correct { border-color: var(--ok); background: rgba(34, 197, 94, 0.22); }
    .choice-btn.wrong { border-color: var(--bad); background: rgba(239, 68, 68, 0.22); }

    .answer-card {
      margin-top: 5px; padding: 6px 8px; border-radius: 9px;
      border: 1px solid rgba(56, 189, 248, 0.45); background: rgba(56, 189, 248, 0.1);
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      font-size: 11px; cursor: pointer;
    }
    .type-row { display: flex; gap: 6px; min-height: 66px; align-items: center; }
    .field-input {
      flex: 1; height: 36px; border-radius: 10px; border: 1px solid var(--border);
      background: var(--panel-2); color: var(--text); padding: 0 10px; font-size: 12px; outline: none;
    }
    .action-btn {
      height: 36px; padding: 0 12px; border-radius: 10px; border: none;
      background: var(--accent); color: #04101d; font-weight: 800; font-size: 12px; cursor: pointer;
    }
    .mini-btn {
      height: 28px; padding: 0 8px; border-radius: 8px; border: 1px solid var(--border);
      background: var(--panel); color: var(--text); font-size: 11px; font-weight: 700; cursor: pointer;
    }

    .footer-bar { display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 8px; min-height: 32px; }
    .foot-btn {
      height: 30px; border-radius: 9px; border: 1px solid var(--border);
      background: var(--panel); color: var(--text); font-size: 12px; font-weight: 700; cursor: pointer;
    }
    .round-tag { font-size: 12px; font-weight: 700; color: var(--muted); text-align: center; }

    .backdrop { position: fixed; inset: 0; background: rgba(2, 6, 14, 0.75); display: none; z-index: 40; }
    .backdrop.open { display: block; }
    .drawer {
      position: fixed; top: 0; left: 0; bottom: 0; width: min(90vw, 344px);
      background: var(--panel); border-right: 1px solid var(--border);
      padding: calc(var(--safe-top) + 10px) 10px calc(var(--safe-bot) + 10px);
      display: flex; flex-direction: column; gap: 6px; z-index: 50;
      transform: translateX(-100%); transition: transform 0.2s ease; overflow-y: auto;
    }
    .drawer.open { transform: translateX(0); }
    .sheet-head { display: flex; align-items: center; justify-content: space-between; padding-bottom: 5px; border-bottom: 1px solid var(--border); }

    .dd-box { border: 1px solid var(--border); border-radius: 11px; background: var(--panel-2); overflow: hidden; }
    .dd-trigger {
      width: 100%; padding: 8px 10px; border: none; background: transparent; color: var(--text);
      font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: space-between; cursor: pointer;
    }
    .dd-list { display: none; max-height: 170px; overflow-y: auto; border-top: 1px solid var(--border); background: rgba(7, 13, 25, 0.55); }
    .dd-list.open { display: block; }
    .cat-toolbar { display: flex; gap: 5px; padding: 6px; border-bottom: 1px solid rgba(148, 163, 184, 0.14); background: rgba(14, 23, 41, 0.7); }
    .cat-search { flex: 1; height: 28px; border-radius: 8px; border: 1px solid var(--border); background: var(--panel-2); color: var(--text); padding: 0 8px; font-size: 11px; outline: none; }
    .dd-item {
      width: 100%; padding: 7px 10px; border: none; border-bottom: 1px solid rgba(148, 163, 184, 0.08);
      background: transparent; color: var(--text); font-size: 12px; text-align: left;
      display: flex; align-items: center; justify-content: space-between; gap: 8px; cursor: pointer;
    }
    .dd-item.active { color: var(--accent); font-weight: 700; background: rgba(56, 189, 248, 0.12); }
    .dd-count { color: var(--muted); font-size: 10.5px; }

    .toggle-row {
      width: 100%; padding: 8px 10px; border: none; border-bottom: 1px solid rgba(148, 163, 184, 0.08);
      background: transparent; color: var(--text); font-size: 12px;
      display: flex; align-items: center; justify-content: space-between; cursor: pointer;
    }
    .switch { width: 34px; height: 18px; border-radius: 999px; background: rgba(148, 163, 184, 0.35); position: relative; transition: background 0.15s ease; flex-shrink: 0; }
    .switch.on { background: var(--accent); }
    .switch::after { content: ""; position: absolute; top: 2px; left: 2px; width: 14px; height: 14px; border-radius: 50%; background: #070d19; transition: transform 0.15s ease; }
    .switch.on::after { transform: translateX(16px); }

    .modal {
      position: fixed; inset: calc(var(--safe-top) + 8px) 10px calc(var(--safe-bot) + 8px);
      max-width: 520px; margin: 0 auto; background: var(--panel); border: 1px solid var(--border);
      border-radius: 15px; padding: 10px; display: none; flex-direction: column; gap: 7px; z-index: 60; overflow: hidden;
    }
    .modal.open { display: flex; }

    .globe-square {
      width: min(56vw, 220px);
      height: min(56vw, 220px);
      margin: 0 auto;
      border-radius: 14px;
      border: 1px solid rgba(56, 189, 248, 0.35);
      background: radial-gradient(circle at 35% 30%, #163766 0%, #060e1c 80%);
      position: relative;
      overflow: hidden;
      flex-shrink: 0;
      touch-action: none;
    }
    #globeCanvas { width: 100%; height: 100%; display: block; }
    .globe-caption {
      position: absolute; left: 6px; right: 6px; bottom: 5px;
      display: flex; justify-content: space-between; gap: 6px;
      font-size: 10px; font-weight: 700; color: #f8fafc;
      text-shadow: 0 1px 3px rgba(0, 0, 0, 0.95); pointer-events: none;
    }

    .scroll-body { flex: 1; overflow-y: auto; display: flex; flex-direction: column; gap: 6px; padding-right: 2px; }
    .card { border: 1px solid var(--border); border-radius: 11px; background: var(--panel-2); padding: 8px 10px; font-size: 12px; }
    .card.selected { border-color: var(--accent); }
    .card-title { font-weight: 700; display: flex; justify-content: space-between; gap: 8px; cursor: pointer; }
    .card-meta { color: var(--muted); font-size: 10px; margin-top: 3px; line-height: 1.35; }
    .card-body { display: none; margin-top: 6px; padding-top: 6px; border-top: 1px solid var(--border); font-size: 11px; color: #cbd5e1; line-height: 1.45; }
    .card.open .card-body { display: block; }
    .builder-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; }
  </style>
</head>
<body>
  <div class="app">
    <header class="topbar">
      <div class="brand-group">
        <button id="menuBtn" class="icon-btn" aria-label="Menu">☰</button>
        <div class="title">VexilloPie</div>
      </div>
      <div class="hud-group">
        <div class="hud-pill">★ <span id="scoreVal">0</span></div>
        <div class="hud-pill">🔥 <span id="streakVal">0</span></div>
        <button id="atlasBtn" class="icon-btn" aria-label="Atlas">🌐</button>
      </div>
    </header>

    <div class="toast-slot">
      <div id="toast" class="toast info" role="status">
        <span id="toastText"></span>
        <button id="toastClose" class="toast-close" aria-label="Dismiss">✕</button>
      </div>
    </div>

    <main class="stage">
      <div class="meta-row">
        <div class="chip-group">
          <span class="chip" id="modeChip">⊞</span>
          <span class="chip" id="catChip">🏳</span>
          <span class="chip" id="subChip">✦</span>
        </div>
        <span class="chip" id="poolChip">0</span>
      </div>

      <div class="visual-timer" aria-hidden="true">
        <div id="visualTimerFill" class="visual-timer-fill"></div>
      </div>

      <div class="grid-2x2">
        <button id="hintRegion" class="hint-btn">🌍 -10</button>
        <button id="hintSymbol" class="hint-btn">✦ -10</button>
        <button id="hintPct" class="hint-btn">% -10</button>
        <button id="hintLetter" class="hint-btn">🔤 -10</button>
      </div>

      <div class="pie-zone">
        <svg id="pieSvg" class="pie-svg" viewBox="-112 -112 224 224" aria-label="Color chart"></svg>
        <div id="legend" class="legend"></div>
      </div>

      <div>
        <div id="answersZone"></div>
        <div id="postCard" class="answer-card" style="display:none;">
          <span id="postCardSummary"></span>
          <span>🌐 ›</span>
        </div>
      </div>
    </main>

    <footer class="footer-bar">
      <button id="prevBtn" class="foot-btn">◀</button>
      <div id="roundLabel" class="round-tag">#1</div>
      <button id="skipBtn" class="foot-btn">⏭</button>
    </footer>
  </div>

  <div id="backdrop" class="backdrop"></div>

  <aside id="drawer" class="drawer" aria-label="Menu">
    <div class="sheet-head">
      <strong>☰</strong>
      <button id="closeDrawerBtn" class="icon-btn" aria-label="Close">✕</button>
    </div>

    <div class="dd-box">
      <button class="dd-trigger" data-dd="ddMode">
        <span>⊞ <span id="lblMode">Choice</span></span><span>▾</span>
      </button>
      <div id="ddMode" class="dd-list">
        <button class="dd-item" data-mode="choice">⊞ Choice</button>
        <button class="dd-item" data-mode="type">⌨ Type</button>
        <button class="dd-item" data-mode="compare">⚖ Compare</button>
        <button class="dd-item" data-mode="blind">◐ Blind</button>
      </div>
    </div>

    <!-- Single unified Categories menu section with search & sort -->
    <div class="dd-box">
      <button class="dd-trigger" data-dd="ddCat">
        <span>🏳 Categories: <span id="lblCat">All</span></span><span>▾</span>
      </button>
      <div id="ddCat" class="dd-list open">
        <div class="cat-toolbar">
          <input id="catSearch" class="cat-search" type="search" placeholder="Search category..." />
          <button id="catSortBtn" class="mini-btn" type="button" title="Toggle sort">A–Z</button>
        </div>
        <div id="catOptions"></div>
      </div>
    </div>

    <div class="dd-box">
      <button class="dd-trigger" data-dd="ddSub">
        <span>✦ <span id="lblSub">All Subsets</span></span><span>▾</span>
      </button>
      <div id="ddSub" class="dd-list">
        <button class="dd-item" data-sub="ALL">✦ All Subsets</button>
        <button class="dd-item" data-sub="Europe">🇪🇺 Europe</button>
        <button class="dd-item" data-sub="Asia">🌏 Asia</button>
        <button class="dd-item" data-sub="Americas">🌎 Americas</button>
        <button class="dd-item" data-sub="Africa">🌍 Africa</button>
        <button class="dd-item" data-sub="Oceania">🌊 Oceania</button>
        <button class="dd-item" data-sub="Tricolour">▥ Tricolour</button>
        <button class="dd-item" data-sub="Bicolour">▤ Bicolour</button>
        <button class="dd-item" data-sub="Cross">✚ Cross</button>
        <button class="dd-item" data-sub="Nordic">✝ Nordic</button>
        <button class="dd-item" data-sub="Celestial">☀ Celestial</button>
        <button class="dd-item" data-sub="Stripes">≡ Stripes</button>
        <button class="dd-item" data-sub="Canton">⚑ Canton</button>
        <button class="dd-item" data-sub="Island">🏝 Island</button>
      </div>
    </div>

    <div class="dd-box">
      <button class="dd-trigger" data-dd="ddToggles">
        <span>⚙ Toggles</span><span>▾</span>
      </button>
      <div id="ddToggles" class="dd-list open">
        <button class="toggle-row" id="togVisualTimer">
          <span>⏳ Visual Clock (Unlimited default)</span>
          <span id="swVisualTimer" class="switch"></span>
        </button>
        <button class="toggle-row" id="togRevealPct">
          <span>% Always Show %</span>
          <span id="swRevealPct" class="switch"></span>
        </button>
        <button class="toggle-row" id="togStrictPool">
          <span>🎯 Strict Filter</span>
          <span id="swStrictPool" class="switch on"></span>
        </button>
      </div>
    </div>

    <div class="grid-2x2">
      <button id="openScorecardBtn" class="hint-btn">📊 Scorecard</button>
      <button id="openBuilderBtn" class="hint-btn">🛠 Builder</button>
      <button id="openGuidesBtn" class="hint-btn">📖 Guides</button>
      <button id="openFaqBtn" class="hint-btn">❓ FAQ</button>
    </div>
    <button id="openManualBtn" class="hint-btn" style="width:100%;">📘 Manual</button>
  </aside>

  <section id="atlasModal" class="modal" aria-label="Atlas">
    <div class="sheet-head">
      <strong>🌐 <span id="atlasCount">0</span></strong>
      <button id="closeAtlasBtn" class="icon-btn" aria-label="Close">✕</button>
    </div>

    <div class="globe-square" id="globeBox" title="Drag to spin • Tap to pause/resume">
      <canvas id="globeCanvas"></canvas>
      <div class="globe-caption">
        <span id="globeCountryName">Globe</span>
        <span id="globeLatLon">0.0°N, 0.0°E</span>
      </div>
    </div>

    <input id="atlasSearch" class="field-input" type="search" placeholder="🔍 name, capital, currency, language, or color" />
    <div id="atlasList" class="scroll-body"></div>
  </section>

  <section id="builderModal" class="modal" aria-label="Level Builder">
    <div class="sheet-head">
      <strong>🛠 Level Builder</strong>
      <button id="closeBuilderBtn" class="icon-btn" aria-label="Close">✕</button>
    </div>
    <div class="scroll-body">
      <input id="bldName" class="field-input" placeholder="Flag Name" />
      <div class="builder-grid">
        <select id="bldCat" class="field-input">
          <option value="Country">Country</option>
          <option value="Subnational">Subnational</option>
          <option value="Historical">Historical</option>
          <option value="Territory">Territory</option>
          <option value="Maritime">Maritime</option>
          <option value="Organization">Organization</option>
        </select>
        <input id="bldRegion" class="field-input" placeholder="Region (e.g. Europe)" />
      </div>
      <div class="builder-grid">
        <input id="bldCapital" class="field-input" placeholder="Capital(s)" />
        <input id="bldCurrency" class="field-input" placeholder="Currency" />
      </div>
      <div class="builder-grid">
        <input id="bldLang" class="field-input" placeholder="Official Language(s)" />
        <input id="bldRatio" class="field-input" placeholder="Ratio (e.g. 2:3)" />
      </div>
      <input id="bldSubsets" class="field-input" placeholder="Subsets (e.g. Tricolour, Europe)" />
      <input id="bldColors" class="field-input" placeholder="Colors (Blue:#002B7F:50, Red:#CE1126:50)" />
      <input id="bldSymbol" class="field-input" placeholder="Symbol & Notes" />
      <button id="bldSaveBtn" class="action-btn">+ Add Flag</button>
    </div>
  </section>

  <section id="infoModal" class="modal" aria-label="Info">
    <div class="sheet-head">
      <strong id="infoTitle">📘</strong>
      <button id="closeInfoBtn" class="icon-btn" aria-label="Close">✕</button>
    </div>
    <div id="infoBody" class="scroll-body"></div>
  </section>

  <script>
    const INITIAL_ENTRIES = __DATASET_JSON__;
    const STATS_KEY = "vexillopie_stats_v1";

    const CATEGORY_META = {
      ALL: { icon: "🏳", label: "All" },
      Country: { icon: "🏛", label: "Country" },
      Subnational: { icon: "🏙", label: "Subnational" },
      Historical: { icon: "📜", label: "Historical" },
      Territory: { icon: "🏝", label: "Territory" },
      Maritime: { icon: "⚓", label: "Maritime" },
      Organization: { icon: "🌐", label: "Organization" }
    };

    const CONTINENTS = [
      [[71,-165],[70,-130],[58,-136],[49,-125],[32,-117],[18,-105],[15,-86],[21,-87],[30,-82],[44,-66],[52,-56],[60,-65],[68,-82]],
      [[8,-80],[11,-71],[4,-77],[-5,-81],[-18,-70],[-35,-72],[-54,-68],[-52,-58],[-34,-53],[-22,-41],[-5,-35],[2,-50]],
      [[71,25],[69,15],[58,5],[43,-9],[36,-6],[44,8],[38,16],[45,13],[36,23],[41,29],[45,38],[56,38],[65,42],[70,28]],
      [[36,26],[31,32],[15,43],[11,51],[-11,40],[-26,33],[-34,18],[-17,12],[5,9],[15,-17],[28,-13],[35,-2]],
      [[72,45],[68,85],[73,135],[60,162],[52,156],[35,139],[35,127],[22,114],[13,101],[1,104],[8,78],[24,67],[27,56],[39,44],[42,28],[55,60],[68,62]],
      [[-12,131],[-18,122],[-26,113],[-35,115],[-38,146],[-28,153],[-15,145]]
    ];

    function normalizeColors(rawColors) {
      const list = Array.isArray(rawColors) && rawColors.length ? rawColors : [{ hue: "Primary", hex: "#38BDF8", pct: 100 }];
      const parsed = list.map((c) => ({
        hue: String(c.hue || c.name || "Color").trim(),
        hex: String(c.hex || "#38BDF8").trim(),
        pct: Math.max(1, Number(c.pct) || 1)
      }));
      const sum = parsed.reduce((a, b) => a + b.pct, 0) || 100;
      let acc = 0;
      return parsed.map((c, idx) => {
        if (idx === parsed.length - 1) return { ...c, pct: Math.max(1, 100 - acc) };
        const pct = Math.max(1, Math.round((c.pct / sum) * 100));
        acc += pct;
        return { ...c, pct };
      });
    }

    function normalizeEntry(item, idx) {
      const subsets = Array.isArray(item.subsets) && item.subsets.length
        ? item.subsets.map((s) => String(s).trim())
        : [String(item.region || "Europe").trim()];
      const colors = normalizeColors(item.colors);
      return {
        id: item.id ?? idx + 1,
        name: String(item.name || `Flag ${idx + 1}`).trim(),
        category: String(item.category || "Country").trim(),
        region: String(item.region || "Europe").trim(),
        capital: String(item.capital || "Unconfirmed across sources").trim(),
        currency: String(item.currency || "Unconfirmed across sources").trim(),
        languages: String(item.languages || "Unconfirmed across sources").trim(),
        ratio: String(item.ratio || "2:3").trim(),
        lat: Number.isFinite(Number(item.lat)) ? Number(item.lat) : 20.0,
        lon: Number.isFinite(Number(item.lon)) ? Number(item.lon) : 10.0,
        subsets,
        colors,
        symbol: String(item.symbol || "Flag emblem and color field.").trim(),
        sources: String(item.sources || "Wikipedia • Wikimedia Commons • CIA World Factbook (multi-source check)").trim()
      };
    }

    let DATASET = INITIAL_ENTRIES.map(normalizeEntry).sort((a, b) => a.name.localeCompare(b.name));

    let stats = { totalScore: 0, rounds: 0, correct: 0, wrong: 0, currentStreak: 0, bestStreak: 0 };
    try {
      const saved = JSON.parse(localStorage.getItem(STATS_KEY) || "null");
      if (saved && typeof saved === "object") stats = Object.assign(stats, saved);
    } catch (_) {}
    function saveStats() { try { localStorage.setItem(STATS_KEY, JSON.stringify(stats)); } catch (_) {} }

    const state = {
      mode: "choice", category: "ALL", subset: "ALL",
      catSort: "alpha", // "alpha" | "count"
      visualTimer: false, // Always starts in unlimited time mode
      revealPct: false, strictPool: true,
      score: stats.totalScore || 0, streak: 0,
      history: [], histIndex: -1,
      toastTimer: null, autoAdvanceTimer: null, visualTimerId: null, visualProgress: 100,
      globeLat: 45.94, globeLon: 24.97, globeLabel: "Romania",
      globeColors: ["#002B7F", "#FCD116", "#CE1126"],
      rotYaw: -24.97 * Math.PI / 180, rotPitch: 24 * Math.PI / 180, targetYaw: null,
      globePaused: false, isDraggingGlobe: false, dragLastX: 0, dragLastY: 0, dragMoved: false
    };

    const $ = (id) => document.getElementById(id);

    function clearAutoAdvance() {
      if (state.autoAdvanceTimer) {
        clearTimeout(state.autoAdvanceTimer);
        state.autoAdvanceTimer = null;
      }
    }

    function showToast(text, kind = "info", ms = 2200) {
      const el = $("toast");
      $("toastText").textContent = text;
      el.className = `toast ${kind} show`;
      clearTimeout(state.toastTimer);
      if (ms > 0) state.toastTimer = setTimeout(() => el.classList.remove("show"), ms);
    }

    function hideToast() {
      clearTimeout(state.toastTimer);
      $("toast").classList.remove("show");
    }

    function renderCategoryOptions() {
      const q = ($("catSearch").value || "").trim().toLowerCase();
      const counts = { ALL: DATASET.length };
      DATASET.forEach((d) => { counts[d.category] = (counts[d.category] || 0) + 1; });

      let keys = Object.keys(CATEGORY_META).filter((k) => {
        if (!q) return true;
        const m = CATEGORY_META[k];
        return m.label.toLowerCase().includes(q) || k.toLowerCase().includes(q);
      });

      if (state.catSort === "count") {
        keys.sort((a, b) => (counts[b] || 0) - (counts[a] || 0) || CATEGORY_META[a].label.localeCompare(CATEGORY_META[b].label));
      } else {
        keys.sort((a, b) => a === "ALL" ? -1 : b === "ALL" ? 1 : CATEGORY_META[a].label.localeCompare(CATEGORY_META[b].label));
      }

      $("catSortBtn").textContent = state.catSort === "alpha" ? "A–Z" : "#";
      const wrap = $("catOptions");
      wrap.innerHTML = "";

      keys.forEach((k) => {
        const m = CATEGORY_META[k];
        const btn = document.createElement("button");
        btn.className = `dd-item ${state.category === k ? "active" : ""}`;
        btn.dataset.cat = k;
        btn.innerHTML = `<span>${m.icon} ${m.label}</span><span class="dd-count">${counts[k] || 0}</span>`;
        btn.addEventListener("click", () => {
          state.category = k;
          state.history = [];
          closeAll();
          nextRound();
        });
        wrap.appendChild(btn);
      });
    }

    function filteredPool() {
      const matches = DATASET.filter((d) => {
        const catOk = state.category === "ALL" || d.category === state.category;
        const subOk = state.subset === "ALL" || d.subsets.includes(state.subset);
        return catOk && subOk;
      });
      if (matches.length >= 4 || state.strictPool) return matches;
      return DATASET;
    }

    function pickDistractors(pool, targetId, n) {
      const candidates = pool.filter((x) => x.id !== targetId);
      const src = candidates.length >= n ? candidates : DATASET.filter((x) => x.id !== targetId);
      const copy = [...src];
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy.slice(0, n);
    }

    function createRound() {
      const pool = filteredPool();
      if (!pool.length) return null;
      const target = pool[Math.floor(Math.random() * pool.length)];
      const choices = [...pickDistractors(pool, target.id, 3), target];
      for (let i = choices.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [choices[i], choices[j]] = [choices[j], choices[i]];
      }
      return { num: state.history.length + 1, target, choices, answered: false, pickedId: null, hints: new Set() };
    }

    function currentRound() { return state.history[state.histIndex] || null; }

    function shouldShowPct(round) {
      return state.revealPct || !!(round && (round.answered || round.hints.has("pct")));
    }

    function renderChartAndLegend(round) {
      const svg = $("pieSvg");
      svg.innerHTML = "";
      const r = 104;
      const blind = state.mode === "blind" && !round.answered;
      const showPct = shouldShowPct(round);
      let angle = -90;

      round.target.colors.forEach((c, idx) => {
        const sweep = (c.pct / 100) * 360;
        const end = angle + sweep;
        const x1 = r * Math.cos((angle * Math.PI) / 180);
        const y1 = r * Math.sin((angle * Math.PI) / 180);
        const x2 = r * Math.cos((end * Math.PI) / 180);
        const y2 = r * Math.sin((end * Math.PI) / 180);
        const largeArc = sweep > 180 ? 1 : 0;

        const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
        if (round.target.colors.length === 1) {
          path.setAttribute("d", `M 0 ${-r} A ${r} ${r} 0 1 1 0 ${r} A ${r} ${r} 0 1 1 0 ${-r} Z`);
        } else {
          path.setAttribute("d", `M 0 0 L ${x1.toFixed(2)} ${y1.toFixed(2)} A ${r} ${r} 0 ${largeArc} 1 ${x2.toFixed(2)} ${y2.toFixed(2)} Z`);
        }
        const blindPalette = ["#334155", "#475569", "#1e293b", "#64748b"];
        path.setAttribute("fill", blind ? blindPalette[idx % blindPalette.length] : c.hex);
        path.setAttribute("stroke", "#070d19");
        path.setAttribute("stroke-width", "2");
        svg.appendChild(path);
        angle = end;
      });

      const legend = $("legend");
      legend.innerHTML = "";
      round.target.colors.forEach((c, idx) => {
        const pill = document.createElement("span");
        pill.className = "leg-pill";
        const dot = document.createElement("span");
        dot.className = "swatch";
        dot.style.background = blind ? "#64748b" : c.hex;
        pill.appendChild(dot);
        const label = blind ? `#${idx + 1}` : c.hue;
        pill.appendChild(document.createTextNode(showPct ? `${label} ${c.pct}%` : label));
        legend.appendChild(pill);
      });
    }

    function renderAnswers(round) {
      const zone = $("answersZone");
      zone.innerHTML = "";

      if (state.mode === "type") {
        const row = document.createElement("div");
        row.className = "type-row";
        const input = document.createElement("input");
        input.type = "text";
        input.className = "field-input";
        input.placeholder = "Type flag name";
        input.disabled = round.answered;
        const btn = document.createElement("button");
        btn.className = "action-btn";
        btn.textContent = "✓";
        btn.disabled = round.answered;
        const submit = () => {
          if (round.answered) return;
          const v = input.value.trim().toLowerCase();
          if (!v) return;
          completeRound(round, v === round.target.name.toLowerCase());
        };
        btn.addEventListener("click", submit);
        input.addEventListener("keydown", (e) => { if (e.key === "Enter") submit(); });
        row.appendChild(input);
        row.appendChild(btn);
        zone.appendChild(row);
        return;
      }

      const grid = document.createElement("div");
      grid.className = "grid-2x2";
      round.choices.forEach((opt) => {
        const btn = document.createElement("button");
        btn.className = "choice-btn";
        btn.disabled = round.answered;
        if (round.answered) {
          if (opt.id === round.target.id) btn.classList.add("correct");
          else if (opt.id === round.pickedId) btn.classList.add("wrong");
        }
        const t = document.createElement("span");
        t.textContent = opt.name;
        const s = document.createElement("span");
        s.className = "choice-sub";
        s.textContent = opt.region;
        btn.appendChild(t);
        btn.appendChild(s);
        btn.addEventListener("click", () => {
          if (round.answered) return;
          round.pickedId = opt.id;
          completeRound(round, opt.id === round.target.id);
        });
        grid.appendChild(btn);
      });
      zone.appendChild(grid);
    }

    function completeRound(round, correct) {
      if (round.answered) return;
      round.answered = true;
      stats.rounds += 1;
      if (correct) {
        state.score += 20;
        state.streak += 1;
        stats.correct += 1;
        showToast(`✓ ${round.target.name} (+20)`, "ok", 2000);
      } else {
        state.streak = 0;
        stats.wrong += 1;
        showToast(`✕ ${round.target.name}`, "bad", 2200);
      }
      stats.totalScore = state.score;
      stats.currentStreak = state.streak;
      if (state.streak > stats.bestStreak) stats.bestStreak = state.streak;
      saveStats();

      renderChartAndLegend(round);
      renderAnswers(round);
      renderPostCard(round);
      updateHud();

      clearAutoAdvance();
      state.autoAdvanceTimer = setTimeout(() => {
        const overlayOpen = !!document.querySelector(".modal.open, .drawer.open");
        if (!overlayOpen && currentRound() === round) {
          nextRound();
        }
      }, 2200);
    }

    function renderPostCard(round) {
      const card = $("postCard");
      if (!round || !round.answered) {
        card.style.display = "none";
        return;
      }
      const f = round.target;
      $("postCardSummary").textContent = `${f.name} • ${f.capital} • ${f.currency} • ${f.languages}`;
      card.style.display = "flex";
      card.onclick = () => openAtlasWithFocus(f.name);
    }

    function startVisualClock() {
      clearInterval(state.visualTimerId);
      const wrap = document.querySelector(".visual-timer");
      wrap.style.display = state.visualTimer ? "block" : "none";
      if (!state.visualTimer) return;
      state.visualProgress = 100;
      $("visualTimerFill").style.width = "100%";
      state.visualTimerId = setInterval(() => {
        state.visualProgress -= 2;
        if (state.visualProgress <= 0) state.visualProgress = 100;
        $("visualTimerFill").style.width = `${state.visualProgress}%`;
      }, 240);
    }

    function updateHud() {
      $("scoreVal").textContent = String(state.score);
      $("streakVal").textContent = String(state.streak);
      $("poolChip").textContent = String(filteredPool().length);
      $("modeChip").textContent = { choice: "⊞", type: "⌨", compare: "⚖", blind: "◐" }[state.mode] || "⊞";
      $("catChip").textContent = state.category === "ALL" ? "🏳" : state.category.slice(0, 3).toUpperCase();
      $("subChip").textContent = state.subset === "ALL" ? "✦" : state.subset.slice(0, 3).toUpperCase();

      $("lblMode").textContent = state.mode[0].toUpperCase() + state.mode.slice(1);
      $("lblCat").textContent = (CATEGORY_META[state.category] || CATEGORY_META.ALL).label;
      $("lblSub").textContent = state.subset === "ALL" ? "All Subsets" : state.subset;

      $("swVisualTimer").className = `switch ${state.visualTimer ? "on" : ""}`;
      $("swRevealPct").className = `switch ${state.revealPct ? "on" : ""}`;
      $("swStrictPool").className = `switch ${state.strictPool ? "on" : ""}`;

      renderCategoryOptions();
      document.querySelectorAll("[data-mode]").forEach((b) => b.classList.toggle("active", b.dataset.mode === state.mode));
      document.querySelectorAll("[data-sub]").forEach((b) => b.classList.toggle("active", b.dataset.sub === state.subset));
    }

    function loadRoundAt(idx) {
      clearAutoAdvance();
      state.histIndex = idx;
      const r = state.history[idx];
      if (!r) {
        $("answersZone").innerHTML = `<div class="card">No entries in filter.</div>`;
        $("postCard").style.display = "none";
        updateHud();
        return;
      }
      $("roundLabel").textContent = `#${r.num}`;
      $("prevBtn").disabled = idx <= 0;
      renderChartAndLegend(r);
      renderAnswers(r);
      renderPostCard(r);
      updateHud();
      startVisualClock();
    }

    function nextRound() {
      clearAutoAdvance();
      const r = createRound();
      if (r) {
        state.history.push(r);
        loadRoundAt(state.history.length - 1);
      } else {
        loadRoundAt(-1);
      }
    }

    function setMode(m, announce = true) {
      clearAutoAdvance();
      state.mode = m;
      state.history = [];
      nextRound();
      if (announce) {
        const msg = {
          choice: "⊞ Unlimited time • Choice mode.",
          type: "⌨ Unlimited time • Type mode.",
          compare: "⚖ Unlimited time • Compare mode.",
          blind: "◐ Unlimited time • Blind mode."
        }[m];
        if (msg) showToast(msg, "info", 2200);
      }
    }

    function useHint(kind) {
      const round = currentRound();
      if (!round || round.answered || round.hints.has(kind)) return;
      round.hints.add(kind);
      state.score = Math.max(0, state.score - 10);
      stats.totalScore = state.score;
      saveStats();
      updateHud();

      if (kind === "region") showToast(`🌍 ${round.target.region}`, "info", 2200);
      if (kind === "symbol") showToast(`✦ ${round.target.symbol}`, "info", 2600);
      if (kind === "pct") {
        renderChartAndLegend(round);
        showToast(`% ${round.target.colors.map((c) => `${c.hue} ${c.pct}%`).join(" • ")}`, "info", 2600);
      }
      if (kind === "letter") showToast(`🔤 ${round.target.name[0].toUpperCase()}...`, "info", 2000);
    }

    // 3D Globe: slower rotation, swipe/drag to spin, tap to stop/resume, flashing flag-color indicator
    function focusGlobe(entry) {
      if (!entry) return;
      state.globeLat = entry.lat;
      state.globeLon = entry.lon;
      state.globeLabel = entry.name;
      const pal = entry.colors.map((c) => c.hex).filter(Boolean);
      state.globeColors = pal.length ? pal : ["#facc15", "#38bdf8", "#f43f5e"];
      state.targetYaw = -entry.lon * Math.PI / 180;
      $("globeCountryName").textContent = `${entry.name} (${entry.region})`;
      const latS = `${Math.abs(entry.lat).toFixed(1)}°${entry.lat >= 0 ? "N" : "S"}`;
      const lonS = `${Math.abs(entry.lon).toFixed(1)}°${entry.lon >= 0 ? "E" : "W"}`;
      $("globeLatLon").textContent = `${latS}, ${lonS}${state.globePaused ? " • PAUSED" : ""}`;
    }

    function projectGlobe(latDeg, lonDeg, cx, cy, radius, yaw, pitch) {
      const lat = latDeg * Math.PI / 180;
      const lon = lonDeg * Math.PI / 180 + yaw;
      const cLat = Math.cos(lat);
      const x = radius * cLat * Math.sin(lon);
      const y = -radius * Math.sin(lat);
      const z = radius * cLat * Math.cos(lon);
      const cP = Math.cos(pitch);
      const sP = Math.sin(pitch);
      return { x: cx + x, y: cy + (y * cP - z * sP), z: y * sP + z * cP };
    }

    function setupGlobeInteractions() {
      const box = $("globeBox");
      if (!box) return;
      box.addEventListener("pointerdown", (e) => {
        state.isDraggingGlobe = true;
        state.dragMoved = false;
        state.targetYaw = null;
        state.dragLastX = e.clientX;
        state.dragLastY = e.clientY;
        box.setPointerCapture(e.pointerId);
      });
      box.addEventListener("pointermove", (e) => {
        if (!state.isDraggingGlobe) return;
        const dx = e.clientX - state.dragLastX;
        const dy = e.clientY - state.dragLastY;
        if (Math.abs(dx) > 2 || Math.abs(dy) > 2) state.dragMoved = true;
        state.dragLastX = e.clientX;
        state.dragLastY = e.clientY;
        state.rotYaw += dx * 0.011;
        state.rotPitch = Math.max(-1.1, Math.min(1.1, state.rotPitch + dy * 0.009));
      });
      box.addEventListener("pointerup", (e) => {
        if (!state.isDraggingGlobe) return;
        state.isDraggingGlobe = false;
        try { box.releasePointerCapture(e.pointerId); } catch (_) {}
        if (!state.dragMoved) {
          state.globePaused = !state.globePaused;
          showToast(state.globePaused ? "Globe stopped (tap to spin)" : "Globe spinning (swipe or tap to stop)", "info", 1500);
        }
      });
      box.addEventListener("pointercancel", () => { state.isDraggingGlobe = false; });
    }

    function startGlobeAnimation() {
      const canvas = $("globeCanvas");
      const ctx = canvas.getContext("2d");
      if (!ctx) return;
      setupGlobeInteractions();

      function tick(now) {
        const rect = canvas.getBoundingClientRect();
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        const w = Math.max(140, Math.floor(rect.width * dpr));
        const h = Math.max(140, Math.floor(rect.height * dpr));
        if (canvas.width !== w || canvas.height !== h) {
          canvas.width = w;
          canvas.height = h;
        }

        if (!state.isDraggingGlobe) {
          if (state.targetYaw !== null) {
            let diff = ((state.targetYaw - state.rotYaw + Math.PI) % (Math.PI * 2)) - Math.PI;
            if (diff < -Math.PI) diff += Math.PI * 2;
            if (Math.abs(diff) < 0.02) {
              state.rotYaw = state.targetYaw;
              state.targetYaw = null;
            } else {
              state.rotYaw += diff * 0.09;
            }
          } else if (!state.globePaused) {
            state.rotYaw += 0.0022;
          }
        }

        const cx = w / 2;
        const cy = h / 2;
        const radius = Math.min(w, h) * 0.44;

        ctx.clearRect(0, 0, w, h);

        const sphereGrad = ctx.createRadialGradient(
          cx - radius * 0.35, cy - radius * 0.35, radius * 0.08,
          cx, cy, radius
        );
        sphereGrad.addColorStop(0, "#2563eb");
        sphereGrad.addColorStop(0.58, "#0f294d");
        sphereGrad.addColorStop(1, "#040b17");
        ctx.fillStyle = sphereGrad;
        ctx.beginPath();
        ctx.arc(cx, cy, radius, 0, Math.PI * 2);
        ctx.fill();

        ctx.save();
        ctx.beginPath();
        ctx.arc(cx, cy, radius, 0, Math.PI * 2);
        ctx.clip();

        ctx.strokeStyle = "rgba(148, 163, 184, 0.16)";
        ctx.lineWidth = 1 * dpr;
        for (let lat = -60; lat <= 60; lat += 30) {
          ctx.beginPath();
          for (let lon = -180; lon <= 180; lon += 10) {
            const p = projectGlobe(lat, lon, cx, cy, radius, state.rotYaw, state.rotPitch);
            if (lon === -180) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          }
          ctx.stroke();
        }
        for (let lon = -150; lon <= 180; lon += 30) {
          ctx.beginPath();
          for (let lat = -80; lat <= 80; lat += 10) {
            const p = projectGlobe(lat, lon, cx, cy, radius, state.rotYaw, state.rotPitch);
            if (lat === -80) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          }
          ctx.stroke();
        }

        ctx.fillStyle = "rgba(74, 222, 128, 0.28)";
        ctx.strokeStyle = "rgba(134, 239, 172, 0.55)";
        ctx.lineWidth = 1.2 * dpr;
        CONTINENTS.forEach((poly) => {
          ctx.beginPath();
          poly.forEach(([lat, lon], i) => {
            const p = projectGlobe(lat, lon, cx, cy, radius, state.rotYaw, state.rotPitch);
            if (i === 0) ctx.moveTo(p.x, p.y);
            else ctx.lineTo(p.x, p.y);
          });
          ctx.closePath();
          ctx.fill();
          ctx.stroke();
        });

        // Flashing indicator cycling through the selected flag's own colors
        const pt = projectGlobe(state.globeLat, state.globeLon, cx, cy, radius, state.rotYaw, state.rotPitch);
        if (pt.z > -radius * 0.2) {
          const pal = state.globeColors.length ? state.globeColors : ["#facc15"];
          const colorIdx = Math.floor(now / 380) % pal.length;
          const activeHex = pal[colorIdx];
          const flashWave = 0.5 + 0.5 * Math.sin(now * 0.014);
          const haloR = (7 + flashWave * 10) * dpr;

          ctx.globalAlpha = pt.z >= 0 ? 0.35 + flashWave * 0.65 : 0.25;
          ctx.strokeStyle = activeHex;
          ctx.lineWidth = 2.6 * dpr;
          ctx.beginPath();
          ctx.arc(pt.x, pt.y, haloR, 0, Math.PI * 2);
          ctx.stroke();

          ctx.globalAlpha = pt.z >= 0 ? 0.55 + flashWave * 0.45 : 0.35;
          ctx.fillStyle = activeHex;
          ctx.strokeStyle = "#f8fafc";
          ctx.lineWidth = 1.6 * dpr;
          ctx.beginPath();
          ctx.arc(pt.x, pt.y, (4.5 + flashWave * 1.5) * dpr, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.globalAlpha = 1;
        }

        ctx.restore();

        ctx.strokeStyle = "rgba(56, 189, 248, 0.5)";
        ctx.lineWidth = 1.5 * dpr;
        ctx.beginPath();
        ctx.arc(cx, cy, radius, 0, Math.PI * 2);
        ctx.stroke();

        requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    }

    function renderAtlas(focusName = "") {
      const q = ($("atlasSearch").value || "").trim().toLowerCase();
      const items = DATASET.filter((d) => {
        if (!q) return true;
        const hay = [
          d.name, d.category, d.region, d.capital, d.currency, d.languages,
          d.ratio, d.subsets.join(" "), d.colors.map((c) => c.hue).join(" "), d.symbol
        ].join(" ").toLowerCase();
        return hay.includes(q);
      });

      $("atlasCount").textContent = String(items.length);
      const list = $("atlasList");
      list.innerHTML = "";

      const focused = (focusName && items.find((x) => x.name.toLowerCase() === focusName.toLowerCase())) || items[0];
      if (focused) focusGlobe(focused);

      items.forEach((item, idx) => {
        const isOpen = focusName ? item.name.toLowerCase() === focusName.toLowerCase() : idx === 0;
        const card = document.createElement("div");
        card.className = `card ${isOpen ? "open selected" : ""}`;
        card.innerHTML = `
          <div class="card-title">
            <span>${item.name}</span>
            <span>${item.category}</span>
          </div>
          <div class="card-meta"><strong>Capital(s):</strong> ${item.capital} • <strong>Currency:</strong> ${item.currency} • <strong>Official language(s):</strong> ${item.languages}</div>
          <div class="card-body">
            <div><strong>Region & Ratio:</strong> ${item.region} • ${item.ratio}</div>
            <div><strong>Subsets:</strong> ${item.subsets.join(", ")}</div>
            <div><strong>Colors:</strong> ${item.colors.map((c) => `${c.hue} (${c.pct}%, ${c.hex})`).join(" • ")}</div>
            <div><strong>Flag & Symbolism:</strong> ${item.symbol}</div>
            <div><strong>Multi-Source Verification:</strong> ${item.sources}</div>
          </div>
        `;
        card.querySelector(".card-title").addEventListener("click", () => {
          list.querySelectorAll(".card.open").forEach((c) => { if (c !== card) c.classList.remove("open"); });
          list.querySelectorAll(".card.selected").forEach((c) => { if (c !== card) c.classList.remove("selected"); });
          card.classList.toggle("open");
          card.classList.add("selected");
          focusGlobe(item);
        });
        list.appendChild(card);
      });
    }

    function openScorecard() {
      const acc = stats.rounds ? Math.round((stats.correct / stats.rounds) * 100) : 0;
      const medals = [
        ["First Win", "Answer 1 flag correctly", stats.correct >= 1],
        ["Streak 5", "Reach a 5-round streak", stats.bestStreak >= 5],
        ["Streak 10", "Reach a 10-round streak", stats.bestStreak >= 10],
        ["Score 100", "Reach 100+ points", stats.totalScore >= 100],
        ["25 Rounds", "Complete 25 rounds", stats.rounds >= 25]
      ];
      $("infoTitle").textContent = "📊 Scorecard";
      $("infoBody").innerHTML = `
        <div class="card open">
          <div class="card-title"><span>Summary</span><span>${acc}% ACC</span></div>
          <div class="card-body">
            <div><strong>Score:</strong> ${stats.totalScore}</div>
            <div><strong>Results:</strong> ${stats.correct} ✓ / ${stats.wrong} ✕ (${stats.rounds} rounds)</div>
            <div><strong>Current Streak:</strong> ${stats.currentStreak} 🔥 • <strong>Best:</strong> ${stats.bestStreak}</div>
          </div>
        </div>
        <div class="card open">
          <div class="card-title"><span>Achievements</span></div>
          <div class="card-body">
            ${medals.map(([t, d, ok]) => `<div style="padding:3px 0;border-top:1px solid rgba(148,163,184,0.12);"><strong>${ok ? "🏆" : "🔒"} ${t}</strong> — ${d}</div>`).join("")}
          </div>
        </div>
      `;
      openModal("infoModal");
    }

    function closeAll() {
      $("drawer").classList.remove("open");
      $("atlasModal").classList.remove("open");
      $("builderModal").classList.remove("open");
      $("infoModal").classList.remove("open");
      $("backdrop").classList.remove("open");
    }

    function openModal(id) {
      clearAutoAdvance();
      closeAll();
      $("backdrop").classList.add("open");
      $(id).classList.add("open");
    }

    function openAtlasWithFocus(name = "") {
      if (name) $("atlasSearch").value = "";
      openModal("atlasModal");
      renderAtlas(name);
    }

    $("menuBtn").addEventListener("click", () => openModal("drawer"));
    $("closeDrawerBtn").addEventListener("click", closeAll);
    $("backdrop").addEventListener("click", closeAll);
    $("toastClose").addEventListener("click", hideToast);

    $("catSearch").addEventListener("input", renderCategoryOptions);
    $("catSortBtn").addEventListener("click", () => {
      state.catSort = state.catSort === "alpha" ? "count" : "alpha";
      renderCategoryOptions();
    });

    $("atlasBtn").addEventListener("click", () => openAtlasWithFocus(""));
    $("closeAtlasBtn").addEventListener("click", closeAll);
    $("atlasSearch").addEventListener("input", () => renderAtlas(""));

    $("openScorecardBtn").addEventListener("click", openScorecard);
    $("openBuilderBtn").addEventListener("click", () => openModal("builderModal"));
    $("closeBuilderBtn").addEventListener("click", closeAll);

    $("openGuidesBtn").addEventListener("click", () => {
      $("infoTitle").textContent = "📖 Guides";
      $("infoBody").innerHTML = [
        ["Unlimited Time", "Starts with unlimited time by default; toggle Visual Clock in Menu if desired."],
        ["⊞ Choice & ⌨ Type", "Pick from 4 choices or type the exact flag name."],
        ["⚖ Compare & ◐ Blind", "Compare color proportions or start with uncolored slices."]
      ].map(([t, b]) => `<div class="card open"><div class="card-title"><span>${t}</span></div><div class="card-body">${b}</div></div>`).join("");
      openModal("infoModal");
    });

    $("openFaqBtn").addEventListener("click", () => {
      $("infoTitle").textContent = "❓ FAQ";
      $("infoBody").innerHTML = [
        ["Multi-Source Policy", "Atlas details reflect cross-checked information from Wikipedia, Wikimedia Commons, CIA World Factbook, and government/UN records."],
        ["3D Globe Controls", "Swipe/drag to rotate, tap to stop/resume, and watch the marker flash through the selected flag's colors."]
      ].map(([t, b]) => `<div class="card open"><div class="card-title"><span>${t}</span></div><div class="card-body">${b}</div></div>`).join("");
      openModal("infoModal");
    });

    $("openManualBtn").addEventListener("click", () => {
      $("infoTitle").textContent = "📘 Manual";
      $("infoBody").innerHTML = [
        ["Menu (☰)", "Search/sort Categories in one menu section, pick mode or subset, and toggle options."],
        ["Atlas (🌐)", "View Capital(s), Currency, and Official language(s) on each card and expand for verified details."]
      ].map(([t, b]) => `<div class="card open"><div class="card-title"><span>${t}</span></div><div class="card-body">${b}</div></div>`).join("");
      openModal("infoModal");
    });

    $("closeInfoBtn").addEventListener("click", closeAll);

    document.querySelectorAll(".dd-trigger").forEach((btn) => {
      btn.addEventListener("click", () => {
        const el = $(btn.dataset.dd);
        if (el) el.classList.toggle("open");
      });
    });

    document.querySelectorAll("[data-mode]").forEach((b) => {
      b.addEventListener("click", () => { closeAll(); setMode(b.dataset.mode, true); });
    });
    document.querySelectorAll("[data-sub]").forEach((b) => {
      b.addEventListener("click", () => { state.subset = b.dataset.sub; state.history = []; closeAll(); nextRound(); });
    });

    $("togVisualTimer").addEventListener("click", () => { state.visualTimer = !state.visualTimer; updateHud(); startVisualClock(); });
    $("togRevealPct").addEventListener("click", () => { state.revealPct = !state.revealPct; updateHud(); const r = currentRound(); if (r) renderChartAndLegend(r); });
    $("togStrictPool").addEventListener("click", () => { state.strictPool = !state.strictPool; state.history = []; nextRound(); });

    $("bldSaveBtn").addEventListener("click", () => {
      const name = $("bldName").value.trim();
      if (!name) return;
      const cols = ($("bldColors").value || "Blue:#002B7F:100").split(",").map((part) => {
        const [hue, hex, pct] = part.split(":").map((x) => (x || "").trim());
        return { hue: hue || "Color", hex: hex || "#38BDF8", pct: Number(pct) || 25 };
      });
      const subs = ($("bldSubsets").value || $("bldRegion").value || "Europe").split(",").map((x) => x.trim()).filter(Boolean);
      const entry = normalizeEntry({
        id: Date.now(), name, category: $("bldCat").value, region: $("bldRegion").value.trim() || "Europe",
        capital: $("bldCapital").value.trim() || "Unconfirmed across sources",
        currency: $("bldCurrency").value.trim() || "Unconfirmed across sources",
        languages: $("bldLang").value.trim() || "Unconfirmed across sources",
        ratio: $("bldRatio").value.trim() || "2:3", lat: 20.0, lon: 10.0,
        subsets: subs, colors: cols, symbol: $("bldSymbol").value.trim() || "Custom flag entry.",
        sources: "User-added entry (verify across Wikipedia, Wikimedia Commons, CIA World Factbook)"
      });
      DATASET.push(entry);
      DATASET.sort((a, b) => a.name.localeCompare(b.name));
      $("bldName").value = "";
      showToast(`+ ${entry.name}`, "ok", 2000);
      openAtlasWithFocus(entry.name);
    });

    $("hintRegion").addEventListener("click", () => useHint("region"));
    $("hintSymbol").addEventListener("click", () => useHint("symbol"));
    $("hintPct").addEventListener("click", () => useHint("pct"));
    $("hintLetter").addEventListener("click", () => useHint("letter"));

    $("prevBtn").addEventListener("click", () => { if (state.histIndex > 0) loadRoundAt(state.histIndex - 1); });
    $("skipBtn").addEventListener("click", nextRound);

    renderCategoryOptions();
    startGlobeAnimation();
    setMode("choice", true);
  </script>
</body>
</html>
"""

rendered = html.replace("__DATASET_JSON__", dataset_json)
out_html.parent.mkdir(parents=True, exist_ok=True)
out_html.write_text(rendered, encoding="utf-8")
print(f"Wrote {len(entries)} entries to {out_html}")