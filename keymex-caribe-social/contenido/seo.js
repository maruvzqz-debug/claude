// Capa de búsqueda (Instagram SEO + Google + IA) aplicada al calendario.
// Volúmenes: Semrush, base de cada país (dic 2026). kw = palabra clave para la 1ª frase del copy y el texto alternativo.
export const SEMRUSH = {
  do: { "bono primera vivienda": 1000, confotur: 720, "ley confotur": 110, deslinde: 390, "certificado de titulo": 140, "fideicomiso inmobiliario": 140,
    "impuesto de transferencia inmobiliaria": 110, "ipi republica dominicana": 110, "residencia por inversion republica dominicana": 10,
    "ballenas samana": 260, jarabacoa: 33100, constanza: 14800, "las terrenas": 22200, "isla saona": 14800, "bahia de las aguilas": 12100,
    "zona colonial": 22200, "carnaval dominicano": 1300, "e ticket republica dominicana": 1300, "casas en venta santo domingo": 720, "agente inmobiliario": 390 },
  us: { "dominican republic real estate": 1900, "punta cana real estate": 880, "airbnb punta cana": 1300, "e ticket republica dominicana": 1300,
    "casas en venta en republica dominicana": 320, "apartamentos en venta en punta cana": 90 },
  ar: { "punta cana": 90500, "republica dominicana": 40500, "departamentos en punta cana": 50, "invertir en republica dominicana": 20 },
};

// fecha → { kw, tags } (los que no figuran usan la regla por pilar)
export const SEO = {
  "2026-12-28": { kw: "comprar propiedad en República Dominicana siendo extranjero", tags: ["#BienesRaicesRD", "#InvertirEnRD", "#RepublicaDominicana"] },
  "2027-01-04": { kw: "CONFOTUR, la ley de incentivo turístico", tags: ["#CONFOTUR", "#InvertirEnRD", "#BienesRaicesRD"] },
  "2027-01-11": { kw: "fideicomiso inmobiliario en República Dominicana", tags: ["#Fideicomiso", "#ComprarEnPlano", "#BienesRaicesRD"] },
  "2027-01-13": { kw: "temporada de ballenas en Samaná", tags: ["#Samana", "#BallenasJorobadas", "#RepublicaDominicana"] },
  "2027-01-18": { kw: "deslinde y certificado de título", tags: ["#Deslinde", "#TituloDePropiedad", "#BienesRaicesRD"] },
  "2027-01-19": { kw: "Bono Primera Vivienda", tags: ["#BonoPrimeraVivienda", "#PrimeraViviendaRD", "#ViviendaDeBajoCosto", "#TuPrimeraCasaRD"] },
  "2027-01-20": { kw: "Jarabacoa y Constanza", tags: ["#Jarabacoa", "#Constanza", "#RepublicaDominicana"] },
  "2027-01-25": { kw: "impuesto de transferencia inmobiliaria y gastos de cierre", tags: ["#ComprarCasa", "#BienesRaicesRD", "#InvertirEnRD"] },
  "2027-01-27": { kw: "alquiler vacacional en Punta Cana", tags: ["#AlquilerVacacional", "#PuntaCana", "#VacacionesRD"] },
  "2027-02-03": { kw: "Carnaval dominicano", tags: ["#CarnavalDominicano", "#LaVega", "#RepublicaDominicana"] },
  "2027-02-08": { kw: "IPI en República Dominicana", tags: ["#IPI", "#ImpuestosRD", "#BienesRaicesRD"] },
  "2027-02-10": { kw: "Las Terrenas, Samaná", tags: ["#LasTerrenas", "#Samana", "#RepublicaDominicana"] },
  "2027-02-11": { kw: "invertir en Punta Cana desde Argentina", tags: ["#PuntaCana", "#InvertirEnRD", "#RepublicaDominicana"] },
  "2027-02-17": { kw: "e-Ticket República Dominicana", tags: ["#eTicketRD", "#ViajarARepublicaDominicana", "#TipsDeViaje"] },
  "2027-02-24": { kw: "Isla Saona desde Bayahíbe", tags: ["#IslaSaona", "#Bayahibe", "#RepublicaDominicana"] },
  "2027-02-25": { kw: "vender casa en República Dominicana", tags: ["#VenderTuCasa", "#BienesRaicesRD", "#KEYMEXCaribe"] },
  "2027-03-01": { kw: "residencia por inversión en República Dominicana", tags: ["#ResidenciaRD", "#InvertirEnRD"] },
  "2027-03-03": { kw: "Zona Colonial de Santo Domingo", tags: ["#ZonaColonial", "#SantoDomingo", "#RepublicaDominicana"] },
  "2027-03-10": { kw: "Puerto Plata y Cabarete", tags: ["#PuertoPlata", "#Cabarete", "#RepublicaDominicana"] },
  "2027-03-17": { kw: "Semana Santa en República Dominicana", tags: ["#SemanaSanta", "#VacacionesRD", "#AlquilerVacacional"] },
  "2027-03-24": { kw: "Bahía de las Águilas", tags: ["#BahiaDeLasAguilas", "#Pedernales", "#RepublicaDominicana"] },
  "2027-03-31": { kw: "Punta Cana, guía de viaje", tags: ["#PuntaCana", "#RepublicaDominicana", "#VacacionesRD"] },
};
// Regla por pilar cuando no hay entrada propia
export const TAGS_PILAR = {
  edu: ["#BienesRaicesRD", "#RepublicaDominicana", "#KEYMEXCaribe"],
  tur: ["#RepublicaDominicana", "#VacacionesRD", "#KEYMEXCaribe"],
  ven: ["#BienesRaicesRD", "#DominicanRepublicRealEstate", "#KEYMEXCaribe"],
  cul: ["#AgenteInmobiliario", "#CarreraInmobiliaria", "#KEYMEXCaribe"],
};
// Posts educativos que también sirven como aporte genuino en Reddit (lo publica una persona real, declarando que trabaja en KEYMEX)
export const REDDIT = ["2026-12-28", "2027-01-04", "2027-01-11", "2027-01-18", "2027-01-19", "2027-01-25", "2027-02-01", "2027-02-08", "2027-02-17", "2027-03-01", "2027-03-15"];
