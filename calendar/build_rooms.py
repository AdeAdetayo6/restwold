import hashlib, datetime as dt, sys
# (lane, title, date, start, end, location, organiser, price, url, note)  start=None -> all-day ; end date for multi-day via 'YYYY-MM-DD..YYYY-MM-DD'
E = [
# December
("Built env","NLA webinar: ethical decision-making (CPD)","2026-12-11","10:00","11:30","Online","New London Architecture","Free","https://nla.london/events/when-priorities-collide-an-interactive-workshop-on-ethical-decision-making",""),
("Architects","NLA London Model Talk","2026-12-11","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-4",""),
("Architects","NLA London Model Talk","2026-12-12","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-4",""),
("Property","London Built Environment Xmas networking","2026-12-14","18:00","20:30","The Burlington Arms, 21 Old Burlington St, London W1S 2JL","London Built Environment","£43.99","https://www.eventbrite.co.uk/e/london-built-environment-xmas-property-networking-at-the-burlington-arms-tickets-1998954239942","End time assumed."),
("Black business","WABA Christmas Business Reception","2026-12-15","18:00","20:30","Zimbabwe House, 429 The Strand, London WC2R 0JT","Westminster Africa Business Association (via LCCI)","£24 + VAT","https://www.londonchamber.co.uk/events/events/events-calendar/waba-christmas-business-reception/","African business community, investors, diplomats."),
("Business","Free AI Masterclass: prepare for the year ahead","2026-12-17","10:00","12:00","LCCI Boardroom, 33 Queen Street, London EC4R 1AP (or Zoom)","DesOConnor.ai via LCCI","Free","https://www.londonchamber.co.uk/events/events/events-calendar/free-ai-masterclass-how-to-prepare-for-the-year-ahead/","Hybrid. Academy dinner is the same evening."),
("Architects","NLA London Model Talk","2026-12-18","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-4",""),
("Property","London Built Environment Christmas party, St James's","2026-12-22","18:00","20:30","Davy's at St James's, Pall Mall, London SW1Y","London Built Environment","~£44 (check)","https://www.eventbrite.co.uk/e/london-built-environments-december-property-sector-networking-in-st-james-tickets-2005038544260","Flagged by Grace's Networking Radar, 9 Dec."),
# January
("Architects","AA talk: The Architecture of Consequence","2027-01-05","18:30","20:00","Architectural Association, 36 Bedford Square, London WC1B 3ES","Architectural Association","Check","https://allevents.in/london/riba","From an aggregator listing; confirm on aaschool.ac.uk."),
("Property","London Built Environment / PropTech at the Gherkin","2027-01-05","18:00","20:30","The Sterling, 30 St Mary Axe, London EC3A 8BF","London Built Environment","from £33","https://www.eventbrite.co.uk/e/london-built-environment-january-property-sector-networking-at-the-gherkin-tickets-1999484439784","End time assumed."),
("Business","LCCI Capital 500 economic survey launch","2027-01-05","15:00","17:00","HSBC, 8 Canada Square, Canary Wharf, London E14 5HQ","London Chamber of Commerce","Free (Community Network)","https://www.londonchamber.co.uk/events/events/events-calendar/lcci-quarterly-economic-survey-(capital-500)-report-launch-jan/","Register for the free LCCI Community Network first."),
("Landlords","pin Clapham meeting","2027-01-06",None,None,"Clapham, London (venue on pin site)","pin (property investors network)","Check","https://pin.co.uk/","Time TBC."),
("Business","Business Junction New Year lunch, Greenwich","2027-01-06","12:30","14:30","The Sail Loft, 11 Victoria Parade, London SE10 9FR","Business Junction","~£35 + VAT guest","https://www.businessjunction.co.uk/events/new-year-networking-lunch-in-greenwich/",""),
("Business","The London Network: founders, tech, investors","2027-01-06","18:00","20:00","London (see listing)","The London Network","Check","https://www.eventbrite.co.uk/e/the-london-network-event-startup-founders-tech-entrepreneurs-investors-tickets-2001549310869",""),
("Architects","AA talk: Designing Technology","2027-01-06",None,None,"Architectural Association, 36 Bedford Square, London WC1B 3ES","Architectural Association","Check","https://allevents.in/london/riba","Time TBC; confirm on aaschool.ac.uk."),
("Landlords","Property Deal Network (PDN) Kensington","2027-01-07","19:00","22:00","The Builders Arms, 1 Kensington Court Place, London W8 5BJ","Property Deal Network","Check","https://fienta.com/property-deal-network-london-kensington-pdn-property-investor-networking-event-205141",""),
("Architects","NLA London Model Talk","2027-01-08","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-5",""),
("Black business","WABA New Year Business Reception","2027-01-11","18:00","20:30","Carlton Club, 69 St James's Street, London SW1A 1PJ","Westminster Africa Business Association (via LCCI)","£30 + VAT","https://www.londonchamber.co.uk/events/events/events-calendar/new-year-business-networking-reception-2027/","Dress code likely formal; check."),
("Property","Women in Property London netwalk","2027-01-13","12:45","14:00","London (meeting point on listing)","Women in Property (South East)","£15 non-member","https://www.womeninproperty.org.uk/branches/south-east/events/ye-feb-27/save-the-date-london-january-netwalk/","Most WiP events welcome all genders; check."),
("Architects","In Conversation with the RIBA President","2027-01-14",None,None,"RIBA, 66 Portland Place, London W1B 1AD (check)","RIBA","Check","https://www.riba.org/whats-on","Time and venue TBC."),
("Architects","NLA London Model Talk","2027-01-15","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-5",""),
("Architects","NLA London Model Talk","2027-01-16","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-5",""),
("Property","Property Nexus: London City networking","2027-01-19","18:30","21:00","Be At One Monument, 28 King William St, London EC4R 9AT","Property Nexus","£35–40","https://www.meetup.com/london-property-networking-group/events/317380941/","End time assumed."),
("Architects","Making Good Places: architecture & socio-economic change","2027-01-19",None,None,"London (see listing)","RIBA-linked","Check","https://allevents.in/london/riba","Aggregator listing; time TBC."),
("Landlords","Tower Hamlets Landlord Open Day","2027-01-20","14:00","17:00","Tower Hamlets Town Hall, 160 Whitechapel Rd, London E1 1BJ","LB Tower Hamlets (NRLA + LLAS speaking)","Free","https://www.eventbrite.co.uk/e/landlord-open-day-tickets-2005074943130","Real landlords in the room. Strong fit for the compliance desk."),
("Property","Property Lunch: City networking lunch","2027-01-20","12:30","14:30","The Anthologist, 58 Gresham St, London EC2V 7BB","Property Lunch","£44","https://www.eventbrite.co.uk/e/city-property-real-estate-networking-lunch-january-2027-tickets-1999771702996",""),
("Architects","Building Centre talk: Timber, health and wealth","2027-01-21","16:30","17:30","The Building Centre, 26 Store St, London WC1E 7BT","The Building Centre","Check","https://www.buildingcentre.co.uk/whats_on",""),
("Architects","NLA London Model Talk","2027-01-22","12:30","13:00","The London Centre, 3 Aldermanbury, London EC2V 7HH","New London Architecture","Free","https://nla.london/events/the-london-model-talk-5",""),
("Landlords","Central London Property Network","2027-01-27",None,None,"The Marble Arch Hotel by Thistle, Bryanston St, London W1H 7EH","Central London Property Network","£27.80","https://www.meetup.com/centrallondonpropertynetwork/","Time TBC; landlords, investors, service providers."),
("Landlords","Landlord Networking London breakfast","2027-01-28","08:00","10:00","Polo Bar, 176 Bishopsgate, London EC2M 4NQ","London Built Environment","£44","https://www.eventbrite.co.uk/e/landlord-networking-london-january-2027-breakfast-event-tickets-2000011641659","Same morning as the developers' breakfast at the same venue."),
("Business","Business Junction networking evening, Moorgate","2027-01-28","17:30","20:30","All Bar One, 127 Finsbury Pavement, London EC2A 1NS","Business Junction","~£35 + VAT guest","https://www.businessjunction.co.uk/events/networking-evening-in-moorgate/",""),
# February
("Architects","Surface Design Show (architects & designers)","2027-02-02..2027-02-04",None,None,"Business Design Centre, 52 Upper St, London N1 0QH","Surface Design Show (RIBA partner)","Check (usually free for trade)","https://specfinish.co.uk/the-surface-design-show-renews-partnership-with-the-royal-institute-of-british-architects-for-sds27/","Architects and specifiers all week."),
("Architects","RIBA AI in Practice Summit","2027-02-03","09:00","18:00","London (likely Business Design Centre, check)","RIBA","Check","https://www.riba.org/whats-on/ai-in-practice-summit-2027/","AI + architects: your two lanes in one room."),
("Property","Property Lunch: Mayfair","2027-02-10","12:30","14:30","Jak's, 43 South Molton St, London W1K 5RS","Property Lunch","£44","https://www.eventbrite.co.uk/e/mayfair-property-real-estate-networking-lunch-february-2027-tickets-2000390009367",""),
("Business","Business Junction Chinese New Year lunch","2027-02-10","12:30","14:30","Leong's Legend, 39 Gerrard St, London W1D 5QD","Business Junction","~£35 + VAT guest","https://www.businessjunction.co.uk/events/chinese-new-year-networking-lunch-in-chinatown/",""),
("Property","Women in Property London netwalk","2027-02-17","12:45","14:00","London (meeting point on listing)","Women in Property (South East)","£15 non-member","https://www.womeninproperty.org.uk/branches/south-east/events/ye-feb-27/save-the-date-london-february-netwalk/",""),
("Property","London Built Environment Mayfair breakfast","2027-02-18","08:00","10:00","Bonds Mayfair, 11-16 Dering St, London W1S 1AQ","London Built Environment","£44","https://www.eventbrite.co.uk/e/london-built-environment-february-2027-mayfair-networking-breakfast-tickets-2000469921386",""),
("Property","London Built Environment St James's evening","2027-02-23","18:00","20:30","Davy's at St James's, Pall Mall, London SW1Y","London Built Environment","£44","https://www.eventbrite.co.uk/e/london-built-environments-february-property-sector-networking-in-st-james-tickets-2000697973496",""),
("Business","Business Junction networking evening, Leicester Sq","2027-02-24","17:30","20:30","All Bar One, 46 Leicester Square, London WC2H 7LU","Business Junction","~£35 + VAT guest","https://www.businessjunction.co.uk/events/networking-evening-in-leicester-square/",""),
("Landlords","LLAS virtual landlord conference & training day","2027-02-25",None,None,"Online","London Landlords Accreditation Scheme","£85","https://www.londonlandlords.org.uk/events/25/llas-atlas-and-partners-virtual-conference-and-training-day/","Compliance CPD; counts toward accreditation."),
# March
("Property","Property Nexus Pre-MIPIM networking","2027-03-02","18:30","21:00","Core Bar, Aldermary House, 10-15 Queen St, London EC4N 1TX","Property Nexus","£40","https://www.meetup.com/london-property-networking-group/events/317380973/",""),
("Property","Property Lunch: Mayfair","2027-03-03","12:30","14:30","Bonds Mayfair, 11-16 Dering St, London W1S 1AQ","Property Lunch","£44","https://www.eventbrite.co.uk/e/mayfair-property-real-estate-networking-lunch-march-2027-tickets-2001006370921",""),
("Landlords","Property Developer Show London","2027-03-10","10:00","15:30","The Kia Oval, London SE11 5SS","Property Developer Show","Free (VIP £25)","https://propertydevelopershow.co.uk/london","SME developers, investors, suppliers."),
("Wealth","NextWealth Live 2027","2027-03-16",None,None,"The Royal Institution, 21 Albemarle St, London W1S 4BS","NextWealth","Check","https://www.tickettailor.com/events/nextwealth","Wealth-management industry room."),
# April onward
("Landlords","Property Investor Show (ExCeL)","2027-04-16..2027-04-18",None,None,"ExCeL London, Royal Victoria Dock, London E16 1XL","Property Investor Show","Free to register","https://www.propertyinvestor.co.uk/","10:00–16:00 each day. On your doorstep."),
("Wealth","Global Property Expo UK","2027-06-05",None,None,"Leonardo Royal Hotel Tower Bridge, 45 Prescot St, London E1 8GP","Global Property Expo","Free visitor pass","https://www.globalpropertyexpo.co.uk/","Overseas investors; confirm date."),
("Black business","Black On The Square (Mayor of London)","2027-09-04",None,None,"Trafalgar Square, London WC2N 5DN","Greater London Authority","Free","https://www.london.gov.uk/events/black-square-2027","Black-owned businesses, workshops."),
("Black business","UK Black Business Week","2027-10-11..2027-10-16",None,None,"London (venues per event)","Black Business Experience","Check","https://www.blackbusinessexperience.com/uk-black-business-week","21 events across the week; confirm 2027 dates."),
]
# Recurring: (lane,title,rrule,first date,start,end,location,organiser,price,url,note)
R = [
("Speaking","Stratford London Toastmasters","FREQ=MONTHLY;BYDAY=1MO,3MO;UNTIL=20270630T235959Z","2026-12-21","18:30","20:30","Stratford Advice Arcade, 107-109 The Grove, London E15 1HP","Toastmasters International","Guests free","https://toastmasters.org/Find-a-Club/04137457-04137457","1st & 3rd Monday. Online attendance allowed. End time assumed."),
("Speaking","Barking Toastmasters","FREQ=MONTHLY;BYDAY=1SA,3SA,5SA;UNTIL=20270630T235959Z","2026-12-19","10:00","12:00","Barking (venue on club page)","Toastmasters International","Guests free","https://www.toastmasters.org/Find-a-Club/06113540","Backup if Monday shifts clash."),
("Trades","BNI Business Opportunity breakfast (Plexal)","FREQ=WEEKLY;BYDAY=TH;UNTIL=20270630T235959Z","2026-12-10","07:15","09:30","Plexal, Here East, Queen Elizabeth Olympic Park, London E20 3BS","BNI","Visitors usually free first time","https://www.eventbrite.co.uk/e/bni-business-opportunity-connect-collaborate-grow-tickets-1652487447439","Trades and local firms. Visit once as a guest. Confirm still weekly before going."),
("Landlords","pin Blackfriars (property investors network)","FREQ=MONTHLY;BYDAY=4TU;UNTIL=20270630T235959Z","2027-01-26","18:45","21:00","Doggett's Coat & Badge, 1 Blackfriars Bridge, London SE1 9UD","pin, host Rupen Patel","£25–30","https://pin.co.uk/meetings/blackfriars/","4th Tuesday monthly."),
]
def uid(*p): return hashlib.sha1("|".join(p).encode()).hexdigest()[:20]+"@restwold-rooms"
def esc(s): return s.replace("\\","\\\\").replace(";","\;").replace(",","\\,").replace("\n","\\n")
def fold(line):
    b=line.encode(); out=[]
    while len(b)>74:
        cut=74
        while (b[cut] & 0xC0)==0x80: cut-=1
        out.append(b[:cut].decode()); b=b" "+b[cut:]
    out.append(b.decode()); return "\r\n".join(out)
now=dt.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
L=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Restwold//Rooms//EN","CALSCALE:GREGORIAN","METHOD:PUBLISH",
"X-WR-CALNAME:Rooms (London networking)","X-WR-CALDESC:Landlords\\, architects\\, Black business\\, wealth and builder events in London. Check each listing before going.","X-WR-TIMEZONE:Europe/London","REFRESH-INTERVAL;VALUE=DURATION:PT12H","X-PUBLISHED-TTL:PT12H",
"BEGIN:VTIMEZONE","TZID:Europe/London","BEGIN:DAYLIGHT","TZOFFSETFROM:+0000","TZOFFSETTO:+0100","TZNAME:BST","DTSTART:19700329T010000","RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU","END:DAYLIGHT","BEGIN:STANDARD","TZOFFSETFROM:+0100","TZOFFSETTO:+0000","TZNAME:GMT","DTSTART:19701025T020000","RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU","END:STANDARD","END:VTIMEZONE"]
def ev(lane,title,date,s,e,loc,org,price,url,note,rrule=None):
    d=date.split("..")
    desc=f"{lane}\nOrganiser: {org}\nPrice: {price}\n{note+chr(10) if note else ''}Check the listing before going: {url}"
    L.extend(["BEGIN:VEVENT",f"UID:{uid(title,date)}",f"DTSTAMP:{now}",f"SUMMARY:{esc(lane+' · '+title+(' (time TBC)' if s is None and len(d)==1 else ''))}"])
    if s is None:
        a=dt.date.fromisoformat(d[0]); b=dt.date.fromisoformat(d[-1])+dt.timedelta(days=1)
        L.extend([f"DTSTART;VALUE=DATE:{a:%Y%m%d}",f"DTEND;VALUE=DATE:{b:%Y%m%d}","TRANSP:TRANSPARENT"])
    else:
        ds=d[0].replace("-","")
        L.extend([f"DTSTART;TZID=Europe/London:{ds}T{s.replace(':','')}00",f"DTEND;TZID=Europe/London:{ds}T{e.replace(':','')}00","TRANSP:TRANSPARENT"])
    if rrule: L.append("RRULE:"+rrule)
    L.extend([f"LOCATION:{esc(loc)}",f"DESCRIPTION:{esc(desc)}",f"URL:{url}",f"CATEGORIES:{esc(lane)}","END:VEVENT"])
for x in E: ev(*x)
for (lane,t,rr,d,s,e,loc,org,pr,url,note) in R: ev(lane,t,d,s,e,loc,org,pr,url,note,rr)
L.append("END:VCALENDAR")
open(sys.argv[1],"w",newline="").write("\r\n".join(fold(l) for l in L)+"\r\n")
print(len(E),"dated +",len(R),"recurring")
