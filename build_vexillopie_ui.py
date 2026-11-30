import json
from pathlib import Path

root = Path(".")
html_path = root / "templates" / "my-app" / "index.html"
pack_path = root / "packs" / "flags-pack.json"

if not html_path.exists():
    raise FileNotFoundError(f"Missing {html_path}")

html = html_path.read_text(encoding="utf-8")

# 197 UN member / observer & widely recognized sovereign states:
# (Name, Region, Capital, Ratio, PrimaryHex, SecondaryHex, TertiaryHex, Symbol)
SOVEREIGN_197 = [
    ("Afghanistan", "Asia", "Kabul", "2:3", "#000000", "#BF0000", "#007A36", "Black, red, and green vertical stripes with national emblem."),
    ("Albania", "Europe", "Tirana", "5:7", "#E41E20", "#000000", "#E41E20", "Crimson field with centered double-headed black eagle."),
    ("Algeria", "Africa", "Algiers", "2:3", "#006233", "#FFFFFF", "#D21034", "Green and white vertical halves with red star and crescent."),
    ("Andorra", "Europe", "Andorra la Vella", "7:10", "#10069F", "#FEDA00", "#D50032", "Blue, yellow, and red vertical tricolour with coat of arms."),
    ("Angola", "Africa", "Luanda", "2:3", "#CC092F", "#000000", "#FFCB00", "Red and black horizontal halves with yellow gear, machete, and star."),
    ("Antigua and Barbuda", "North America", "Saint John's", "2:3", "#CE1126", "#000000", "#0072C6", "Rising sun, blue band, black field, and red flanking triangles."),
    ("Argentina", "South America", "Buenos Aires", "9:14", "#74ACDF", "#FFFFFF", "#F6B40E", "Sky-blue and white horizontal bands with Sun of May."),
    ("Armenia", "Asia", "Yerevan", "1:2", "#D90012", "#0033A0", "#F2A800", "Horizontal red, blue, and apricot bands."),
    ("Australia", "Oceania", "Canberra", "1:2", "#00008B", "#FFFFFF", "#FF0000", "Blue ensign with Union Jack, Commonwealth Star, and Southern Cross."),
    ("Austria", "Europe", "Vienna", "2:3", "#ED2939", "#FFFFFF", "#ED2939", "Red-white-red horizontal tricolour."),
    ("Azerbaijan", "Asia", "Baku", "1:2", "#00B5E2", "#EF3340", "#509E2F", "Blue, red, and green horizontal bands with white crescent and star."),
    ("Bahamas", "North America", "Nassau", "1:2", "#00778B", "#FFC72C", "#000000", "Aquamarine and gold horizontal stripes with black hoist triangle."),
    ("Bahrain", "Asia", "Manama", "3:5", "#CE1126", "#FFFFFF", "#CE1126", "White hoist band with five-point serrated edge beside crimson field."),
    ("Bangladesh", "Asia", "Dhaka", "3:5", "#006A4E", "#F42A41", "#006A4E", "Crimson disc slightly offset toward hoist on dark green field."),
    ("Barbados", "North America", "Bridgetown", "2:3", "#00267F", "#FFC726", "#00267F", "Ultramarine and gold vertical bands with black trident head."),
    ("Belarus", "Europe", "Minsk", "1:2", "#C8313E", "#4AA657", "#FFFFFF", "Red and green horizontal bands with traditional Belarusian ornament."),
    ("Belgium", "Europe", "Brussels", "13:15", "#000000", "#FDDA24", "#EF3340", "Vertical black, yellow, and red tricolour."),
    ("Belize", "North America", "Belmopan", "2:3", "#003F87", "#D90F19", "#FFFFFF", "Royal blue field with red borders and central coat of arms."),
    ("Benin", "Africa", "Porto-Novo", "2:3", "#008751", "#FCD116", "#E8112D", "Green hoist band with yellow and red horizontal fly bands."),
    ("Bhutan", "Asia", "Thimphu", "2:3", "#FF4E12", "#FFD520", "#FFFFFF", "Diagonally divided yellow and orange field with white Thunder Dragon."),
    ("Bolivia", "South America", "Sucre", "15:22", "#D52B1E", "#F9E300", "#007934", "Horizontal red, yellow, and green bands."),
    ("Bosnia and Herzegovina", "Europe", "Sarajevo", "1:2", "#002395", "#FECB00", "#FFFFFF", "Blue field with yellow triangle and white stars."),
    ("Botswana", "Africa", "Gaborone", "2:3", "#75AADB", "#000000", "#FFFFFF", "Light blue field with black horizontal stripe fimbriated in white."),
    ("Brazil", "South America", "Brasília", "7:10", "#009B3A", "#FFDF00", "#002776", "Green field, yellow lozenge, starry blue celestial globe."),
    ("Brunei", "Asia", "Bandar Seri Begawan", "1:2", "#F7E017", "#FFFFFF", "#000000", "Yellow field with white and black diagonal bands and red crest."),
    ("Bulgaria", "Europe", "Sofia", "3:5", "#FFFFFF", "#00966E", "#D62612", "Horizontal white, green, and red bands."),
    ("Burkina Faso", "Africa", "Ouagadougou", "2:3", "#EF2B2D", "#009E49", "#FCD116", "Red and green horizontal halves with centered yellow five-point star."),
    ("Burundi", "Africa", "Gitega", "3:5", "#1EB53A", "#CE1126", "#FFFFFF", "White saltire dividing red and green quarters with central disc and stars."),
    ("Cabo Verde", "Africa", "Praia", "3:5", "#003893", "#FFFFFF", "#CF2027", "Blue field with white-bordered red stripe and circle of ten gold stars."),
    ("Cambodia", "Asia", "Phnom Penh", "2:3", "#032EA1", "#E00025", "#FFFFFF", "Blue and red horizontal bands with white three-towered Angkor Wat."),
    ("Cameroon", "Africa", "Yaoundé", "2:3", "#007A5E", "#CE1126", "#FCD116", "Vertical green, red, and yellow bands with gold star on center stripe."),
    ("Canada", "North America", "Ottawa", "1:2", "#D80621", "#FFFFFF", "#D80621", "Canadian pale with 11-point red maple leaf."),
    ("Central African Republic", "Africa", "Bangui", "3:5", "#003082", "#289728", "#FFCE00", "Four horizontal stripes with red vertical band and yellow star."),
    ("Chad", "Africa", "N'Djamena", "2:3", "#002664", "#FECB00", "#C60C30", "Vertical blue, gold, and red tricolour."),
    ("Chile", "South America", "Santiago", "2:3", "#FFFFFF", "#D52B1E", "#0039A6", "White upper and red lower fields with blue canton star."),
    ("China", "Asia", "Beijing", "2:3", "#DE2910", "#FFDE00", "#DE2910", "Red field with large gold star and four smaller stars."),
    ("Colombia", "South America", "Bogotá", "2:3", "#FCD116", "#003893", "#CE1126", "Wide yellow upper band over blue and red lower bands."),
    ("Comoros", "Africa", "Moroni", "3:5", "#FCD116", "#FFFFFF", "#EF2B2D", "Four horizontal stripes with green hoist triangle, crescent, and stars."),
    ("Congo, Democratic Republic of the", "Africa", "Kinshasa", "3:4", "#007FFF", "#F7D618", "#CE1021", "Sky-blue field with diagonal red stripe bordered in yellow and star."),
    ("Congo, Republic of the", "Africa", "Brazzaville", "2:3", "#009543", "#FBDE4A", "#DC241F", "Green and red triangles divided by a diagonal yellow band."),
    ("Costa Rica", "North America", "San José", "3:5", "#002B7F", "#FFFFFF", "#CE1126", "Blue, white, wider red, white, and blue horizontal stripes."),
    ("Côte d'Ivoire", "Africa", "Yamoussoukro", "2:3", "#F77F00", "#FFFFFF", "#009E60", "Vertical orange, white, and green tricolour."),
    ("Croatia", "Europe", "Zagreb", "1:2", "#FF0000", "#FFFFFF", "#171796", "Red, white, and blue horizontal tricolour with checkered shield."),
    ("Cuba", "North America", "Havana", "1:2", "#002A8F", "#FFFFFF", "#CF142B", "Blue and white stripes with red hoist triangle and white star."),
    ("Cyprus", "Europe", "Nicosia", "3:5", "#FFFFFF", "#D47600", "#4E5B31", "White field with copper-orange island map and olive branches."),
    ("Czechia", "Europe", "Prague", "2:3", "#FFFFFF", "#D7141A", "#11457E", "White and red horizontal halves with blue hoist triangle."),
    ("Denmark", "Europe", "Copenhagen", "28:37", "#C8102E", "#FFFFFF", "#C8102E", "Dannebrog red field with white Nordic cross."),
    ("Djibouti", "Africa", "Djibouti", "2:3", "#6AB2E7", "#12AD2B", "#D7141A", "Light blue and green halves with white triangle and red star."),
    ("Dominica", "North America", "Roseau", "1:2", "#006B3F", "#FCD116", "#D41C30", "Green field with cross stripes, red disc, ten stars, and Sisserou parrot."),
    ("Dominican Republic", "North America", "Santo Domingo", "2:3", "#002D62", "#CE1126", "#FFFFFF", "Quartered blue and red panels divided by white cross and coat of arms."),
    ("Ecuador", "South America", "Quito", "2:3", "#FFD100", "#034EA2", "#ED1C24", "Wide yellow band over blue and red bands with central coat of arms."),
    ("Egypt", "Africa", "Cairo", "2:3", "#CE1126", "#FFFFFF", "#000000", "Horizontal red, white, and black bands with Eagle of Saladin."),
    ("El Salvador", "North America", "San Salvador", "189:335", "#0F47AF", "#FFFFFF", "#0F47AF", "Blue and white horizontal stripes with central coat of arms."),
    ("Equatorial Guinea", "Africa", "Malabo", "2:3", "#3E9A00", "#FFFFFF", "#E32118", "Green, white, and red horizontal bands with blue triangle and emblem."),
    ("Eritrea", "Africa", "Asmara", "1:2", "#12AD2B", "#EA0437", "#4189DD", "Red triangle separating green and blue triangles with gold olive wreath."),
    ("Estonia", "Europe", "Tallinn", "7:11", "#0072CE", "#000000", "#FFFFFF", "Horizontal blue, black, and white tricolour."),
    ("Eswatini", "Africa", "Mbabane", "2:3", "#3E5EB9", "#FFD900", "#B11623", "Blue and red stripes bordered in gold with Nguni shield and spears."),
    ("Ethiopia", "Africa", "Addis Ababa", "1:2", "#078930", "#FCDD09", "#DA121A", "Green, yellow, and red horizontal bands with blue disc and gold star."),
    ("Fiji", "Oceania", "Suva", "1:2", "#68BFE3", "#FFFFFF", "#CE1126", "Light blue ensign with Union Jack and shield of St. George and lions."),
    ("Finland", "Europe", "Helsinki", "11:18", "#FFFFFF", "#003580", "#FFFFFF", "Siniristilippu white field with blue Nordic cross."),
    ("France", "Europe", "Paris", "2:3", "#0055A4", "#FFFFFF", "#EF4135", "Vertical blue, white, and red tricolour."),
    ("Gabon", "Africa", "Libreville", "3:4", "#009E60", "#FCD116", "#3A75C4", "Horizontal green, yellow, and blue bands."),
    ("Gambia", "Africa", "Banjul", "2:3", "#CE1126", "#0C1C8C", "#3A7728", "Red, blue, and green horizontal bands separated by white fimbriations."),
    ("Georgia", "Asia", "Tbilisi", "2:3", "#FFFFFF", "#FF0000", "#FFFFFF", "White field with large central red cross and four smaller crosslets."),
    ("Germany", "Europe", "Berlin", "3:5", "#000000", "#DD0000", "#FFCE00", "Horizontal black, red, and gold tricolour."),
    ("Ghana", "Africa", "Accra", "2:3", "#CE1126", "#FCD116", "#006B3F", "Horizontal red, gold, and green bands with central black star."),
    ("Greece", "Europe", "Athens", "2:3", "#0D5EAF", "#FFFFFF", "#0D5EAF", "Nine alternating blue and white stripes with canton cross."),
    ("Grenada", "North America", "St. George's", "3:5", "#CE1126", "#FCD116", "#007A5E", "Red border with gold stars, green and yellow triangles, and nutmeg pod."),
    ("Guatemala", "North America", "Guatemala City", "5:8", "#4997D0", "#FFFFFF", "#4997D0", "Sky-blue and white vertical bands with central coat of arms and quetzal."),
    ("Guinea", "Africa", "Conakry", "2:3", "#CE1126", "#FCD116", "#009460", "Vertical red, yellow, and green tricolour."),
    ("Guinea-Bissau", "Africa", "Bissau", "1:2", "#FCD116", "#009E49", "#CE1126", "Red hoist band with black star and yellow and green horizontal bands."),
    ("Guyana", "South America", "Georgetown", "3:5", "#009E49", "#FCD116", "#CE1126", "Green field with gold and red triangles bordered in white and black."),
    ("Haiti", "North America", "Port-au-Prince", "3:5", "#00209F", "#D21034", "#FFFFFF", "Blue and red horizontal halves with central white rectangle and emblem."),
    ("Holy See", "Europe", "Vatican City", "1:1", "#FFE000", "#FFFFFF", "#D4AF37", "Vertical yellow and white halves with crossed keys and papal tiara."),
    ("Honduras", "North America", "Tegucigalpa", "1:2", "#0073CF", "#FFFFFF", "#0073CF", "Turquoise-blue and white horizontal stripes with five central stars."),
    ("Hungary", "Europe", "Budapest", "1:2", "#CD2A3E", "#FFFFFF", "#436F4D", "Horizontal red, white, and green tricolour."),
    ("Iceland", "Europe", "Reykjavík", "18:25", "#02529C", "#FFFFFF", "#DC1E35", "Blue field with red Nordic cross bordered in white."),
    ("India", "Asia", "New Delhi", "2:3", "#FF9933", "#FFFFFF", "#138808", "Saffron, white, and green bands with navy 24-spoke Ashoka Chakra."),
    ("Indonesia", "Asia", "Jakarta", "2:3", "#CE1126", "#FFFFFF", "#CE1126", "Sang Saka Merah Putih: red upper and white lower horizontal bands."),
    ("Iran", "Asia", "Tehran", "4:7", "#239F40", "#FFFFFF", "#DA0000", "Green, white, and red horizontal bands with stylized emblem and script."),
    ("Iraq", "Asia", "Baghdad", "2:3", "#CE1126", "#FFFFFF", "#007A3D", "Horizontal red, white, and black bands with green Kufic inscription."),
    ("Ireland", "Europe", "Dublin", "1:2", "#169B62", "#FFFFFF", "#FF883E", "Vertical green, white, and orange tricolour."),
    ("Israel", "Asia", "Jerusalem", "8:11", "#FFFFFF", "#0038B8", "#FFFFFF", "White field with two horizontal blue stripes and central Star of David."),
    ("Italy", "Europe", "Rome", "2:3", "#009246", "#FFFFFF", "#CE2B37", "Vertical green, white, and red tricolour."),
    ("Jamaica", "North America", "Kingston", "1:2", "#009B3A", "#FED100", "#000000", "Gold saltire dividing green and black triangles."),
    ("Japan", "Asia", "Tokyo", "2:3", "#FFFFFF", "#BC002D", "#FFFFFF", "Hinomaru crimson disc centered on a white field."),
    ("Jordan", "Asia", "Amman", "1:2", "#000000", "#FFFFFF", "#007A3D", "Black, white, and green bands with red hoist chevron and white star."),
    ("Kazakhstan", "Asia", "Astana", "1:2", "#00AFCA", "#FEC50C", "#00AFCA", "Sky-blue field with golden sun, steppe eagle, and ornamental border."),
    ("Kenya", "Africa", "Nairobi", "2:3", "#006600", "#BB0000", "#000000", "Black, red, and green bands with white fimbriation and Maasai shield."),
    ("Kiribati", "Oceania", "South Tarawa", "1:2", "#CE1126", "#003F87", "#FCD116", "Rising sun and frigatebird over blue-and-white waves on red field."),
    ("Korea, North", "Asia", "Pyongyang", "1:2", "#024FA2", "#ED1C27", "#FFFFFF", "Blue, white, and red horizontal stripes with red star in white disc."),
    ("Korea, South", "Asia", "Seoul", "2:3", "#FFFFFF", "#0047A0", "#CD2E3A", "Taegeukgeuk: red-and-blue taegeuk on white field with four trigrams."),
    ("Kuwait", "Asia", "Kuwait City", "1:2", "#007A3D", "#FFFFFF", "#CE1126", "Green, white, and red horizontal bands with black hoist trapezoid."),
    ("Kyrgyzstan", "Asia", "Bishkek", "3:5", "#E8112D", "#FFEF00", "#E8112D", "Red field with golden 40-ray sun and stylized tunduk lattice."),
    ("Laos", "Asia", "Vientiane", "2:3", "#CE1126", "#002868", "#FFFFFF", "Red, wider blue, and red horizontal stripes with centered white disc."),
    ("Latvia", "Europe", "Riga", "1:2", "#9E3039", "#FFFFFF", "#9E3039", "Carmine-white-carmine horizontal bands with narrow central white stripe."),
    ("Lebanon", "Asia", "Beirut", "2:3", "#ED1C24", "#FFFFFF", "#00A651", "Red, wider white, and red horizontal stripes with green cedar tree."),
    ("Lesotho", "Africa", "Maseru", "2:3", "#00209F", "#FFFFFF", "#009543", "Blue, white, and green horizontal stripes with black mokorotlo hat."),
    ("Liberia", "Africa", "Monrovia", "10:19", "#BF0A30", "#FFFFFF", "#002868", "Eleven red and white stripes with blue canton and single white star."),
    ("Libya", "Africa", "Tripoli", "1:2", "#239E46", "#000000", "#E70013", "Red, black, and green horizontal bands with white crescent and star."),
    ("Liechtenstein", "Europe", "Vaduz", "3:5", "#002B7F", "#CE1126", "#FFD83D", "Blue and red horizontal halves with gold princely crown in hoist."),
    ("Lithuania", "Europe", "Vilnius", "3:5", "#FDB913", "#006A44", "#C1272D", "Horizontal yellow, green, and red tricolour."),
    ("Luxembourg", "Europe", "Luxembourg", "3:5", "#EA1E38", "#FFFFFF", "#51ADDA", "Horizontal red, white, and light-blue tricolour."),
    ("Madagascar", "Africa", "Antananarivo", "2:3", "#FFFFFF", "#FC3D32", "#007E3A", "White hoist band beside red and green horizontal fly bands."),
    ("Malawi", "Africa", "Lilongwe", "2:3", "#000000", "#CE1126", "#339E35", "Black, red, and green horizontal bands with rising red sun."),
    ("Malaysia", "Asia", "Kuala Lumpur", "1:2", "#CC0001", "#FFFFFF", "#010066", "Jalur Gemilang: 14 red and white stripes with blue canton, crescent, and star."),
    ("Maldives", "Asia", "Malé", "2:3", "#D21034", "#007E3A", "#FFFFFF", "Red field with central green rectangle and vertical white crescent."),
    ("Mali", "Africa", "Bamako", "2:3", "#14B53A", "#FCD116", "#CE1126", "Vertical green, gold, and red tricolour."),
    ("Malta", "Europe", "Valletta", "2:3", "#FFFFFF", "#CF142B", "#FFFFFF", "White and red vertical halves with George Cross in upper-left canton."),
    ("Marshall Islands", "Oceania", "Majuro", "10:19", "#003893", "#DD7500", "#FFFFFF", "Blue field with orange and white diagonal bands and 24-point star."),
    ("Mauritania", "Africa", "Nouakchott", "2:3", "#00A95C", "#FFD100", "#D01C1F", "Green field with gold crescent and star framed by red top and bottom bars."),
    ("Mauritius", "Africa", "Port Louis", "2:3", "#EA2839", "#1A206D", "#FFD500", "Four horizontal stripes of red, blue, yellow, and green."),
    ("Mexico", "North America", "Mexico City", "4:7", "#006847", "#FFFFFF", "#CE1126", "Green, white, and red vertical tricolour with central coat of arms."),
    ("Micronesia", "Oceania", "Palikir", "10:19", "#75B2DD", "#FFFFFF", "#75B2DD", "Light blue field with four white five-pointed stars in diamond pattern."),
    ("Moldova", "Europe", "Chișinău", "1:2", "#003DA5", "#FFD100", "#CC092F", "Vertical blue, yellow, and red tricolour with central coat of arms."),
    ("Monaco", "Europe", "Monaco", "4:5", "#CE1126", "#FFFFFF", "#CE1126", "Red and white horizontal bicolour."),
    ("Mongolia", "Asia", "Ulaanbaatar", "1:2", "#C4272F", "#015197", "#F9CF02", "Red-blue-red vertical bands with yellow Soyombo symbol on hoist."),
    ("Montenegro", "Europe", "Podgorica", "1:2", "#C40308", "#D3AF37", "#C40308", "Red field with gold border and double-headed eagle coat of arms."),
    ("Morocco", "Africa", "Rabat", "2:3", "#C1272D", "#006233", "#C1272D", "Red field with centered five-pointed green pentagram outline."),
    ("Mozambique", "Africa", "Maputo", "2:3", "#007168", "#000000", "#FCE100", "Green, black, and yellow horizontal stripes with red triangle and emblem."),
    ("Myanmar", "Asia", "Naypyidaw", "2:3", "#FECB00", "#34B233", "#EA2839", "Yellow, green, and red horizontal stripes with large central white star."),
    ("Namibia", "Africa", "Windhoek", "2:3", "#003580", "#D21034", "#009543", "Blue and green triangles separated by red band fimbriated in white with sun."),
    ("Nauru", "Oceania", "Yaren", "1:2", "#002B7F", "#FFC61E", "#FFFFFF", "Royal blue field with thin gold stripe and 12-point white star below."),
    ("Nepal", "Asia", "Kathmandu", "4:3", "#DC143C", "#003893", "#FFFFFF", "Double-pennant crimson silhouette with blue border, moon, and sun."),
    ("Netherlands", "Europe", "Amsterdam", "2:3", "#AE1C28", "#FFFFFF", "#21468B", "Horizontal red, white, and blue tricolour."),
    ("New Zealand", "Oceania", "Wellington", "1:2", "#00247D", "#FFFFFF", "#CC142B", "Royal blue ensign with Union Jack and four red stars with white borders."),
    ("Nicaragua", "North America", "Managua", "3:5", "#0067C6", "#FFFFFF", "#0067C6", "Blue and white horizontal stripes with central triangle coat of arms."),
    ("Niger", "Africa", "Niamey", "6:7", "#E05206", "#FFFFFF", "#0DB02B", "Orange, white, and green horizontal bands with central orange disc."),
    ("Nigeria", "Africa", "Abuja", "1:2", "#008751", "#FFFFFF", "#008751", "Vertical green-white-green tricolour."),
    ("North Macedonia", "Europe", "Skopje", "1:2", "#D20000", "#FFE600", "#D20000", "Red field with central golden sun and eight radiating rays."),
    ("Norway", "Europe", "Oslo", "8:11", "#BA0C2F", "#00205B", "#FFFFFF", "Red field with navy Nordic cross fimbriated in white."),
    ("Oman", "Asia", "Muscat", "1:2", "#FFFFFF", "#DB161B", "#008000", "White, red, and green horizontal stripes with red hoist band and emblem."),
    ("Pakistan", "Asia", "Islamabad", "2:3", "#01411C", "#FFFFFF", "#01411C", "Dark green field with white hoist stripe, crescent, and five-point star."),
    ("Palau", "Oceania", "Ngerulmud", "3:5", "#4AADD6", "#FFDE00", "#4AADD6", "Light blue field with slightly hoist-offset golden full moon disc."),
    ("Palestine", "Asia", "Jerusalem", "1:2", "#000000", "#FFFFFF", "#007A3D", "Black, white, and green horizontal stripes with red hoist triangle."),
    ("Panama", "North America", "Panama City", "2:3", "#FFFFFF", "#D21034", "#005293", "Quartered white and red/blue panels with blue and red five-point stars."),
    ("Papua New Guinea", "Oceania", "Port Moresby", "3:4", "#000000", "#CE1126", "#FCD116", "Diagonally divided black and red field with Raggiana bird and Southern Cross."),
    ("Paraguay", "South America", "Asunción", "3:5", "#D52B1E", "#FFFFFF", "#0038A8", "Red, white, and blue horizontal stripes with distinct obverse and reverse seals."),
    ("Peru", "South America", "Lima", "2:3", "#D91023", "#FFFFFF", "#D91023", "Vertical red-white-red bands."),
    ("Philippines", "Asia", "Manila", "1:2", "#0038A8", "#CE1126", "#FCD116", "Blue and red horizontal halves with white hoist triangle, sun, and three stars."),
    ("Poland", "Europe", "Warsaw", "5:8", "#FFFFFF", "#DC143C", "#FFFFFF", "Equal horizontal white upper and crimson lower bands."),
    ("Portugal", "Europe", "Lisbon", "2:3", "#006600", "#FF0000", "#FFCC00", "Green hoist and red fly with armillary sphere and Portuguese shield."),
    ("Qatar", "Asia", "Doha", "11:28", "#8D1B3D", "#FFFFFF", "#8D1B3D", "White hoist band with nine-point serrated edge beside maroon field."),
    ("Romania", "Europe", "Bucharest", "2:3", "#002B7F", "#FCD116", "#CE1126", "Vertical blue, gold, and red tricolour."),
    ("Russia", "Europe", "Moscow", "2:3", "#FFFFFF", "#0039A6", "#D52B1E", "Horizontal white, blue, and red tricolour."),
    ("Rwanda", "Africa", "Kigali", "2:3", "#00A1DE", "#FAD201", "#20603D", "Blue, yellow, and green horizontal bands with 24-ray golden sun."),
    ("Saint Kitts and Nevis", "North America", "Basseterre", "2:3", "#009E49", "#CE1126", "#FCD116", "Green and red triangles separated by black band with two white stars."),
    ("Saint Lucia", "North America", "Castries", "1:2", "#6CF", "#000000", "#FCD116", "Cerulean blue field with central gold and black-edged white triangle."),
    ("Saint Vincent and the Grenadines", "North America", "Kingstown", "2:3", "#0072C6", "#FCD116", "#009E60", "Blue, gold, and green vertical bands with three green diamonds in V."),
    ("Samoa", "Oceania", "Apia", "1:2", "#CE1126", "#002B7F", "#FFFFFF", "Red field with blue canton bearing five white stars of the Southern Cross."),
    ("San Marino", "Europe", "San Marino", "3:4", "#FFFFFF", "#5EB6E4", "#FFFFFF", "White and light-blue horizontal bands with central coat of arms."),
    ("São Tomé and Príncipe", "Africa", "São Tomé", "1:2", "#12AD2B", "#FFCE00", "#D21034", "Green, wider yellow, and green stripes with red triangle and two black stars."),
    ("Saudi Arabia", "Asia", "Riyadh", "2:3", "#006C35", "#FFFFFF", "#006C35", "Green field with white thuluth inscription and horizontal saber below."),
    ("Senegal", "Africa", "Dakar", "2:3", "#00853F", "#FDEF42", "#E31B23", "Vertical green, yellow, and red tricolour with centered green star."),
    ("Serbia", "Europe", "Belgrade", "2:3", "#C6363C", "#0C4076", "#FFFFFF", "Horizontal red, blue, and white tricolour with coat of arms."),
    ("Seychelles", "Africa", "Victoria", "1:2", "#003F87", "#FCD116", "#D62828", "Five radiating bands of blue, yellow, red, white, and green from hoist."),
    ("Sierra Leone", "Africa", "Freetown", "2:3", "#1EB53A", "#FFFFFF", "#0072C6", "Horizontal green, white, and light-blue bands."),
    ("Singapore", "Asia", "Singapore", "2:3", "#EF3340", "#FFFFFF", "#EF3340", "Red upper and white lower halves with white crescent and five stars."),
    ("Slovakia", "Europe", "Bratislava", "2:3", "#FFFFFF", "#0B4EA2", "#EE1C25", "White, blue, and red horizontal bands with coat of arms on hoist."),
    ("Slovenia", "Europe", "Ljubljana", "1:2", "#FFFFFF", "#005DA4", "#ED1C24", "White, blue, and red horizontal bands with Triglav coat of arms."),
    ("Solomon Islands", "Oceania", "Honiara", "1:2", "#0051BA", "#215B33", "#FCD116", "Blue and green triangles divided by gold band with five white stars."),
    ("Somalia", "Africa", "Mogadishu", "2:3", "#4189DD", "#FFFFFF", "#4189DD", "United Nations blue field with centered five-pointed white star."),
    ("South Africa", "Africa", "Pretoria", "2:3", "#007749", "#E03C31", "#001489", "Converging Y-shaped band uniting green, black, gold, white, red, and blue."),
    ("South Sudan", "Africa", "Juba", "1:2", "#000000", "#DA121A", "#0F47AF", "Black, red, and green horizontal bands with blue hoist triangle and gold star."),
    ("Spain", "Europe", "Madrid", "2:3", "#AA151B", "#F1BF00", "#AA151B", "Red-yellow-red horizontal bands with coat of arms."),
    ("Sri Lanka", "Asia", "Sri Jayawardenepura Kotte", "1:2", "#8D153A", "#FFBE29", "#EB7400", "Maroon panel with golden lion and sword beside green and orange bands."),
    ("Sudan", "Africa", "Khartoum", "1:2", "#D21034", "#FFFFFF", "#007229", "Red, white, and black horizontal stripes with green hoist triangle."),
    ("Suriname", "South America", "Paramaribo", "2:3", "#377E3F", "#FFFFFF", "#B40A2D", "Green, white, wider red, white, and green stripes with central gold star."),
    ("Sweden", "Europe", "Stockholm", "5:8", "#005293", "#FECB00", "#005293", "Nordic cross shifted toward the hoist on blue field."),
    ("Switzerland", "Europe", "Bern", "1:1", "#D52B1E", "#FFFFFF", "#D52B1E", "Square red field with centered white Greek cross."),
    ("Syria", "Asia", "Damascus", "2:3", "#007A3D", "#FFFFFF", "#000000", "Green, white, and black horizontal bands with three red stars."),
    ("Tajikistan", "Asia", "Dushanbe", "1:2", "#CC0000", "#FFFFFF", "#F8C300", "Red, wider white, and green horizontal stripes with crown and seven stars."),
    ("Tanzania", "Africa", "Dodoma", "2:3", "#1EB53A", "#00A3DD", "#FCD116", "Green and sky-blue triangles divided by black band fimbriated in gold."),
    ("Thailand", "Asia", "Bangkok", "2:3", "#2D2A4A", "#A51931", "#FFFFFF", "Trairanga: five horizontal stripes of red, white, wider blue, white, red."),
    ("Timor-Leste", "Asia", "Dili", "1:2", "#DA291C", "#FFC72C", "#000000", "Red field with black and yellow hoist triangles and white star."),
    ("Togo", "Africa", "Lomé", "2:3", "#006A4E", "#FFCE00", "#D21034", "Five green and yellow horizontal stripes with red canton and white star."),
    ("Tonga", "Oceania", "Nukuʻalofa", "1:2", "#C10000", "#FFFFFF", "#C10000", "Red field with white canton bearing a red cross."),
    ("Trinidad and Tobago", "North America", "Port of Spain", "3:5", "#DA1A35", "#FFFFFF", "#000000", "Red field with white-bordered black diagonal band from upper hoist."),
    ("Tunisia", "Africa", "Tunis", "2:3", "#E70013", "#FFFFFF", "#E70013", "Red field with central white disc containing red crescent and star."),
    ("Turkey", "Asia", "Ankara", "2:3", "#E30A17", "#FFFFFF", "#E30A17", "Ay Yıldız: red field with white crescent and five-pointed star."),
    ("Turkmenistan", "Asia", "Ashgabat", "2:3", "#00843D", "#D22630", "#FFFFFF", "Green field with red vertical stripe, five carpet guls, crescent, and stars."),
    ("Tuvalu", "Oceania", "Funafuti", "1:2", "#5B92E5", "#FFFFFF", "#FFCE00", "Light blue ensign with Union Jack and nine gold stars."),
    ("Uganda", "Africa", "Kampala", "2:3", "#000000", "#FCDC04", "#D90000", "Six black, gold, and red horizontal stripes with central crested crane."),
    ("Ukraine", "Europe", "Kyiv", "2:3", "#0057B7", "#FFD700", "#0057B7", "Equal horizontal blue upper and yellow lower bands."),
    ("United Arab Emirates", "Asia", "Abu Dhabi", "1:2", "#00732F", "#FFFFFF", "#000000", "Green, white, and black horizontal stripes with red hoist bar."),
    ("United Kingdom", "Europe", "London", "1:2", "#012169", "#FFFFFF", "#C8102E", "Union Jack combining crosses of St. George, St. Andrew, and St. Patrick."),
    ("United States", "North America", "Washington, D.C.", "10:19", "#B22234", "#3C3B6E", "#FFFFFF", "Thirteen red and white stripes with blue canton and fifty white stars."),
    ("Uruguay", "South America", "Montevideo", "2:3", "#FFFFFF", "#0038A8", "#FCD116", "Nine white and blue horizontal stripes with Sun of May in white canton."),
    ("Uzbekistan", "Asia", "Tashkent", "1:2", "#0099B5", "#FFFFFF", "#1EB53A", "Blue, white, and green horizontal bands with red fimbriations, crescent, and stars."),
    ("Vanuatu", "Oceania", "Port Vila", "3:5", "#D21034", "#009543", "#000000", "Red and green panels separated by black-edged yellow Y with boar tusk."),
    ("Venezuela", "South America", "Caracas", "2:3", "#FCE116", "#0033A0", "#EF3340", "Yellow, blue, and red horizontal bands with arc of eight white stars."),
    ("Vietnam", "Asia", "Hanoi", "2:3", "#DA251D", "#FFFF00", "#DA251D", "Red field with centered five-pointed golden star."),
    ("Yemen", "Asia", "Sana'a", "2:3", "#CE1126", "#FFFFFF", "#000000", "Horizontal red, white, and black tricolour."),
    ("Zambia", "Africa", "Lusaka", "2:3", "#198A00", "#DE2010", "#EF7D00", "Green field with red, black, and orange vertical stripes and fish eagle."),
    ("Zimbabwe", "Africa", "Harare", "1:2", "#006400", "#FFD200", "#D40000", "Seven green, gold, red, and black stripes with white triangle and Zimbabwe bird."),
]

EXTRA_NON_SOVEREIGN = [
    ("Scotland", "Subnational", "Europe", "Edinburgh", "3:5", "#005EB8", "#FFFFFF", "#005EB8", "Saltire diagonal white cross on azure field."),
    ("Bavaria", "Subnational", "Europe", "Munich", "3:5", "#FFFFFF", "#00AEEF", "#FFFFFF", "White and light-blue horizontal bands."),
    ("California", "Subnational", "North America", "Sacramento", "2:3", "#FFFFFF", "#B71234", "#6E472B", "White field with grizzly bear, red star, and bottom stripe."),
    ("Texas", "Subnational", "North America", "Austin", "2:3", "#002868", "#BF0A30", "#FFFFFF", "Blue hoist bar with white star beside white and red stripes."),
    ("Catalonia", "Subnational", "Europe", "Barcelona", "2:3", "#FCDD09", "#DA121A", "#FCDD09", "Senyera gold field with four horizontal red stripes."),
    ("Quebec (Patriote)", "Subnational", "North America", "Quebec City", "2:3", "#009A49", "#FFFFFF", "#E4002B", "1837–1838 green, white, and red horizontal banner."),
    ("Greenland", "Territory", "North America", "Nuuk", "2:3", "#FFFFFF", "#D00C33", "#FFFFFF", "White and red horizontal bands with offset two-tone circle."),
    ("Faroe Islands", "Territory", "Europe", "Tórshavn", "8:11", "#FFFFFF", "#0065BD", "#ED2939", "White field with blue cross and red inner cross."),
    ("Puerto Rico", "Territory", "North America", "San Juan", "2:3", "#ED0000", "#FFFFFF", "#0050A0", "Red and white stripes with blue hoist triangle and star."),
    ("Kingdom of Prussia (1892)", "Historical", "Europe", "Berlin", "2:3", "#000000", "#FFFFFF", "#000000", "Black-white-black horizontal stripes with Prussian eagle."),
    ("Gran Colombia", "Historical", "South America", "Bogotá", "2:3", "#FCD116", "#003893", "#CE1126", "1819–1831 yellow, blue, and red horizontal tricolour."),
    ("German Empire (1871–1918)", "Historical", "Europe", "Berlin", "2:3", "#000000", "#FFFFFF", "#D00C33", "Black, white, and red horizontal tricolour."),
    ("Red Ensign", "Maritime", "Europe", "—", "1:2", "#C8102E", "#FFFFFF", "#012169", "Red maritime ensign with canton flag."),
    ("White Ensign", "Maritime", "Europe", "—", "1:2", "#FFFFFF", "#C8102E", "#012169", "St. George cross with Union Jack in canton."),
    ("European Union", "Organization", "Europe", "Brussels", "2:3", "#003399", "#FFCC00", "#003399", "Circle of twelve gold five-pointed stars on blue field."),
    ("United Nations", "Organization", "Global", "New York", "2:3", "#4B92DB", "#FFFFFF", "#4B92DB", "World map projection framed by olive branches on UN blue."),
    ("NATO", "Organization", "Global", "Brussels", "2:3", "#004990", "#FFFFFF", "#004990", "Dark blue field with white four-point compass star and ring."),
]

def build_catalog():
    entries = []
    seen = set()

    def infer_subsets(name, region, ratio, sym, cat):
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
        if cat == "Territory" or region in ("Oceania",) or any(k in txt for k in ("island", "islands", "maldives", "sri lanka", "cyprus", "cabo verde", "são tomé", "bahrain", "singapore", "taiwan")):
            subs.append("Island")
        if not subs:
            subs.append(region or "Global")
        return list(dict.fromkeys(subs))

    for i, (name, reg, cap, ratio, c1, c2, c3, sym) in enumerate(SOVEREIGN_197, start=1):
        key = name.lower().strip()
        if key in seen:
            continue
        seen.add(key)
        entries.append({
            "id": i,
            "name": name,
            "category": "Country",
            "region": reg,
            "capital": cap,
            "ratio": ratio,
            "subsets": infer_subsets(name, reg, ratio, sym, "Country"),
            "colors": [
                {"hue": "Primary", "hex": c1, "pct": 52},
                {"hue": "Secondary", "hex": c2, "pct": 30},
                {"hue": "Accent", "hex": c3, "pct": 18},
            ],
            "symbol": sym,
        })

    for i, (name, cat, reg, cap, ratio, c1, c2, c3, sym) in enumerate(EXTRA_NON_SOVEREIGN, start=300):
        key = name.lower().strip()
        if key in seen:
            continue
        seen.add(key)
        entries.append({
            "id": i,
            "name": name,
            "category": cat,
            "region": reg,
            "capital": cap,
            "ratio": ratio,
            "subsets": infer_subsets(name, reg, ratio, sym, cat),
            "colors": [
                {"hue": "Primary", "hex": c1, "pct": 55},
                {"hue": "Secondary", "hex": c2, "pct": 28},
                {"hue": "Accent", "hex": c3, "pct": 17},
            ],
            "symbol": sym,
        })

    if pack_path.exists():
        try:
            raw = json.loads(pack_path.read_text(encoding="utf-8"))
            items = raw if isinstance(raw, list) else next((v for v in raw.values() if isinstance(v, list)), [])
            for idx, it in enumerate(items, start=1000):
                nm = str(it.get("name") or "").strip()
                if not nm or "Banner #" in nm or nm.lower() in seen:
                    continue
                seen.add(nm.lower())
                reg = str(it.get("region") or it.get("continent") or "Europe").strip()
                cat = str(it.get("category") or "Country").strip()
                sym = str(it.get("symbol") or "Flag color composition.").strip()
                subs = it.get("subsets") if isinstance(it.get("subsets"), list) and it.get("subsets") else infer_subsets(nm, reg, str(it.get("ratio") or "2:3"), sym, cat)
                raw_cols = it.get("colors") or []
                cols = [
                    {
                        "hue": str(c.get("hue") or c.get("name") or "Color"),
                        "hex": str(c.get("hex") or "#38BDF8"),
                        "pct": max(1, int(c.get("pct") or c.get("percentage") or 25)),
                    }
                    for c in raw_cols
                ] or [{"hue": "Primary", "hex": "#38BDF8", "pct": 100}]
                entries.append({
                    "id": it.get("id", idx),
                    "name": nm,
                    "category": cat,
                    "region": reg,
                    "capital": str(it.get("capital") or "—"),
                    "ratio": str(it.get("ratio") or "2:3"),
                    "subsets": [str(s) for s in subs],
                    "colors": cols,
                    "symbol": sym,
                })
        except Exception:
            pass

    entries.sort(key=lambda x: x["name"].lower())
    return entries

catalog = build_catalog()
catalog_json = json.dumps(catalog, ensure_ascii=False)

# Populate subset dropdown options
subset_items_html = """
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
""".strip()

if 'id="ddSub"' in html:
    s_sub = html.index('id="ddSub"')
    open_div = html.find(">", s_sub)
    close_div = html.find("</div>", open_div)
    if open_div != -1 and close_div != -1:
        html = html[:open_div + 1] + "\n        " + subset_items_html + "\n      " + html[close_div:]

# Inject catalog expansion & subset filtering hook
old_cat_start = '<script id="vpCatalogAndSubsets">'
if old_cat_start in html:
    cs = html.index(old_cat_start)
    ce = html.find("</script>", cs)
    if ce != -1:
        html = html[:cs] + html[ce + len("</script>"):]

catalog_script = f"""<script id="vpCatalogAndSubsets">
(function() {{
  const FULL_CATALOG = {catalog_json};

  window.addEventListener("DOMContentLoaded", () => {{
    // Merge all 197 countries + extra flags into global DATASET if present
    try {{
      if (Array.isArray(window.DATASET)) {{
        const existing = new Set(window.DATASET.map((x) => String(x.name || "").toLowerCase().trim()));
        FULL_CATALOG.forEach((item) => {{
          const k = String(item.name || "").toLowerCase().trim();
          if (!existing.has(k)) {{
            existing.add(k);
            window.DATASET.push(item);
          }}
        }});
        window.DATASET.sort((a, b) => String(a.name).localeCompare(String(b.name)));
      }}
    }} catch (_) {{}}

    // Refresh Atlas list if currently open
    const atlasSearch = document.getElementById("atlasSearch");
    if (atlasSearch && document.getElementById("atlasModal")?.classList.contains("open")) {{
      atlasSearch.dispatchEvent(new Event("input", {{ bubbles: true }}));
    }}
  }});
}})();
</script>"""

if "</body>" in html:
    html = html.replace("</body>", catalog_script + "\n</body>")

html_path.write_text(html, encoding="utf-8")
print(f"Injected {len(catalog)} flags and full subset list into {html_path}")