"""Illustrated presenter, drawn as SVG layers and rendered to sprites.
One config per profession: change colours, hair, outfit, props and backdrop."""
import io, math, cairosvg, numpy as np
from PIL import Image

PW, PH = 440, 640

STUDENT = dict(
    skin="#EDBE98", skin_shade="#D9A27A", hair="#3B2A20", outfit="#F2B63D", outfit_shade="#D99A22",
    accent="#56CCF2", wall_top="#2A3D70", wall_bot="#141D3A",
)

STUDENT.update(room="study", outfit_style="hoodie", hair_style="bun", glasses=True)
MANAGER = dict(skin="#C8936C", skin_shade="#B07C58", hair="#1F1A1A", outfit="#2F4A7A", outfit_shade="#22375C",
    accent="#F4F1DE", wall_top="#34405F", wall_bot="#151B2E", room="office", outfit_style="blazer", hair_style="short", glasses=False)
TEACHER = dict(skin="#8D5A3B", skin_shade="#74452B", hair="#1A1210", outfit="#9C3D4E", outfit_shade="#7E2F3E",
    accent="#CFE3F5", wall_top="#5A4636", wall_bot="#2B2019", room="classroom", outfit_style="cardigan", hair_style="curly",
    glasses=False, beard=True)
DOCTOR = dict(skin="#E3B48E", skin_shade="#C99670", hair="#2A1F2E", outfit="#F7F9FB", outfit_shade="#D5DEE6",
    accent="#2A9D8F", wall_top="#DCEBEA", wall_bot="#9FC3C4", room="clinic", outfit_style="coat", hair_style="bob",
    glasses=False)
DEVELOPER = dict(skin="#F5D5BC", skin_shade="#E2B497", hair="#B4532A", outfit="#3B4252", outfit_shade="#2A2F3B",
    accent="#7EE787", tee="#E9EEF3", wall_top="#2E2A4A", wall_bot="#14121F", room="devroom", outfit_style="zip_hoodie",
    hair_style="quiff", glasses="square")
SHOPOWNER = dict(skin="#6B4430", skin_shade="#553423", hair="#17110E", outfit="#E9DCC6", outfit_shade="#C9B79B",
    accent="#E07A3F", apron="#2F6F68", apron_shade="#235650", wall_top="#F3E3C8", wall_bot="#D9BE95", room="shop", outfit_style="apron",
    hair_style="waves", glasses=False)
DENTIST = dict(skin="#A8714D", skin_shade="#8E5C3B", hair="#18161C", outfit="#5B8DC9", outfit_shade="#4673AD",
    accent="#7FD1C1", mask="#BFE3F2", wall_top="#FCEFE3", wall_bot="#F0CDB6", room="dental", outfit_style="scrubs",
    hair_style="side_part", glasses=False)
LAWYER = dict(skin="#E9C2A0", skin_shade="#D3A47F", hair="#141218", outfit="#3B3F4C", outfit_shade="#2A2D37",
    accent="#C9A227", blouse="#F6F2EA", wall_top="#6B4A3A", wall_bot="#3A251C", room="law_office", outfit_style="suit",
    hair_style="long_straight", glasses="thin")
NURSE = dict(skin="#D9A47A", skin_shade="#BF8A60", hair="#1C1714", outfit="#7A2E4A", outfit_shade="#5E2238",
    accent="#F2B63D", undershirt="#2B2F3A", wall_top="#E8EAF4", wall_bot="#C3C9E0", room="ward", outfit_style="nurse_scrubs",
    hair_style="buzz", glasses=True)
MARKETER = dict(skin="#F0C7A0", skin_shade="#D9A982", hair="#121014", outfit="#4A6FA5", outfit_shade="#38578A",
    accent="#FF6B6B", tee="#F4F1DE", wall_top="#FFE2CF", wall_bot="#F6B99B", room="agency", outfit_style="denim_shirt",
    hair_style="fringe", glasses=False)
ACCOUNTANT = dict(skin="#B9825C", skin_shade="#9F6A46", hair="#1A1414", outfit="#2F5D50", outfit_shade="#234A3F",
    accent="#E9A23B", shirt="#F6F1E7", wall_top="#E3ECDD", wall_bot="#B8CDB1", room="ledger_office", outfit_style="sweater_vest",
    hair_style="ponytail", glasses="thin")
DESIGNER = dict(skin="#5C3A24", skin_shade="#47291A", hair="#141010", outfit="#E4B33C", outfit_shade="#C69524",
    accent="#7B5CE0", wall_top="#F4EFE6", wall_bot="#DCD3C4", room="design_studio", outfit_style="turtleneck",
    hair_style="afro", glasses=False, earrings="#E4B33C")
SALES = dict(skin="#B9835A", skin_shade="#9E6A44", hair="#1E1612", outfit="#CFE0F2", outfit_shade="#A9C3DE",
    accent="#F25F4C", tie="#1F3A5F", wall_top="#E6EEF6", wall_bot="#BFD0E2", room="sales_floor", outfit_style="oxford_tie",
    hair_style="slick_back", glasses=False, stubble=True)
HR = dict(skin="#E0B48C", skin_shade="#C8976E", hair="#C9C6C2", outfit="#E9735A", outfit_shade="#C95A43",
    accent="#2B7A78", scarf="#2B7A78", scarf_dot="#F6D365", wall_top="#F1EAF4", wall_bot="#D3C6DC", room="people_office", outfit_style="blouse_scarf",
    hair_style="pixie", glasses="cat_eye", earrings_stud="#F6D365")
REALTOR = dict(skin="#D8A27C", skin_shade="#BE875F", hair="#8A3B22", outfit="#5B3A8C", outfit_shade="#46296F",
    accent="#F2A541", top="#FBF4E6", gold="#E0A526", wall_top="#FFF7DA", wall_bot="#F1DDA4", room="open_house", outfit_style="open_blazer",
    hair_style="long_curly", glasses=False, earrings_stud="#E0A526")
RESEARCHER = dict(skin="#C99872", skin_shade="#AE7D58", hair="#B9B4AC", outfit="#F7F8FA", outfit_shade="#D3DAE2",
    accent="#3A7CA5", sweater="#3B5B4A", sweater_shade="#2C4638", wall_top="#E4EEF0", wall_bot="#B9CDD2", room="lab", outfit_style="lab_coat",
    hair_style="receding", glasses=True, beard=True)
SUPPORT = dict(skin="#D6A27A", skin_shade="#BC875F", hair="#1A1418", outfit="#3157C9", outfit_shade="#2443A3",
    accent="#FFC857", wall_top="#E3F4EF", wall_bot="#B7DCD1", room="support_desk", outfit_style="polo",
    hair_style="space_buns", glasses=False, headset="#2B2F3A")
JOURNALIST = dict(skin="#C68E62", skin_shade="#AA7349", hair="#2A1E18", outfit="#5E6B3F", outfit_shade="#485330",
    accent="#E63946", tee="#D5D9DE", tee_shade="#B4BAC2", wall_top="#3A4658", wall_bot="#1E2532", room="newsroom", outfit_style="field_jacket",
    hair_style="tousled", glasses=False, stubble=True, mustache=True)
ARCHITECT = dict(skin="#F1CDA8", skin_shade="#DCAE86", hair="#121216", outfit="#B5543A", outfit_shade="#93412B",
    accent="#F2C14E", tee="#26282E", tee_shade="#17181C", wall_top="#E9E5DE", wall_bot="#C9C2B6", room="drafting_studio", outfit_style="overshirt",
    hair_style="asym_bob", glasses="round_thick", earrings_stud="#D9DDE2")
PHARMACIST = dict(skin="#7A4A2E", skin_shade="#633A22", hair="#141012", outfit="#F5F7F8", outfit_shade="#D2DBE0",
    accent="#1F8A7A", wall_top="#EAF4EF", wall_bot="#C2DDD2", room="pharmacy", outfit_style="pharmacy_tunic",
    hair_style="flat_fade", glasses="browline", goatee=True, mustache=True)
ELECTRICIAN = dict(skin="#C48A62", skin_shade="#A87048", hair="#3A1F1A", outfit="#2E3E5C", outfit_shade="#223049",
    accent="#F2C230", tee="#E07B39", tee_shade="#BF6328", wall_top="#E3E8EE", wall_bot="#B9C3CF", room="workshop", outfit_style="bib_overalls",
    hair_style="side_braid", glasses=False, safety_glasses=True, earrings_stud="#F2C230")
FREELANCER = dict(skin="#A86B47", skin_shade="#8E5636", hair="#1A1412", outfit="#B23A3A", outfit_shade="#8A2A2C",
    accent="#F4C95D", tee="#F2E6CF", tee_shade="#D6C6A8", wall_top="#2F4E57", wall_bot="#1C3038", room="home_studio", outfit_style="flannel",
    hair_style="man_bun", glasses=False, beard=True, headphones="#2B2F3A")
CHEF = dict(skin="#9C6B4A", skin_shade="#82563A", hair="#17110F", outfit="#FAFAF7", outfit_shade="#D9DCD8",
    accent="#C8352E", cap="#22262E", cap_shade="#14171C", wall_top="#F4F1EA", wall_bot="#D9D3C6", room="kitchen", outfit_style="chef_jacket",
    hair_style="skull_cap", glasses=False, beard=True)
JOB_SEEKER = dict(skin="#C99A78", skin_shade="#AE7F5E", hair="#2A1E1A", outfit="#7FA38A", outfit_shade="#628A70",
    accent="#F2B84B", hijab="#7A3E5C", hijab_shade="#5E2E46", strap="#8A5A3C", wall_top="#35554A", wall_bot="#1E3530", room="library_nook",
    outfit_style="knit_sweater", hair_style="hijab", glasses=False)
ANALYST = dict(skin="#B57E57", skin_shade="#9A6542", hair="#16120F", outfit="#5E8C6A", outfit_shade="#4A7356",
    accent="#F2A541", shirt="#EEF2F6", shirt_shade="#C9D3DC", wall_top="#1F3B45", wall_bot="#0F2128", room="data_desk", outfit_style="quarter_zip",
    hair_style="swoop", glasses="tortoise", stubble=True)
PROJECT_MANAGER = dict(skin="#6E4430", skin_shade="#58331F", hair="#1A1210", outfit="#1F7A74", outfit_shade="#17605B",
    accent="#F2B84B", wall_top="#3B2E4A", wall_bot="#1F1828", room="pm_office", outfit_style="wrap_top",
    hair_style="locs_bun", glasses=False, earrings="#F2B84B")
SOCIAL_WORKER = dict(skin="#E6BE98", skin_shade="#CDA07A", hair="#17161A", grey="#9C9AA0", outfit="#2F5E4E", outfit_shade="#224739",
    accent="#E8735A", shirt="#A9C4DE", shirt_shade="#86A6C4", wall_top="#F3E6D6", wall_bot="#DCC4A8", room="community_office",
    outfit_style="fleece_vest", hair_style="crew_grey", glasses=False)
PHOTOGRAPHER = dict(skin="#F3D2B8", skin_shade="#DEB296", hair="#9A4A26", outfit="#2B2E35", outfit_shade="#1D1F24",
    accent="#E9B949", beanie="#D98E3A", beanie_shade="#B8722A", strap="#2F6F7A", wall_top="#3A3F47", wall_bot="#1E2126", room="photo_studio",
    outfit_style="camera_tee", hair_style="beanie_waves", glasses=False, freckles=True, earrings_stud="#E9B949")
TRANSLATOR = dict(skin="#C9A07C", skin_shade="#AF865F", hair="#8F8A84", hair_dark="#4A4440", outfit="#5A2E46", outfit_shade="#431F33",
    accent="#3FA7A0", shirt="#E9EEF2", shirt_shade="#C3CDD6", neck_headset="#24272E", wall_top="#E8E1D6", wall_bot="#C9BCA6", room="interp_booth",
    outfit_style="shawl_cardigan", hair_style="silver_swept", glasses="wire_round", beard=True)
VET = dict(skin="#A8704A", skin_shade="#8E5A37", hair="#1C1310", outfit="#3E9C9A", outfit_shade="#2F7E7C",
    accent="#F28C5A", under="#2E3A52", under_shade="#222C40", steth="#2B2F3A", wall_top="#EAF3F1", wall_bot="#C6DFDA", room="vet_exam",
    outfit_style="vet_scrubs", hair_style="curly_pony", glasses=False, earrings_stud="#F28C5A")
FARMER = dict(skin="#B07A52", skin_shade="#95633F", hair="#1E1814", grey="#8E8984", outfit="#B98A47", outfit_shade="#9A7036",
    accent="#3E6B3A", collar="#5A3A26", henley="#8E3B2F", henley_shade="#722C23", cap="#3E6B3A", cap_shade="#2E5229", mesh="#EFE6D2",
    wall_top="#C89A6A", wall_bot="#9C6E45", room="farm_office", outfit_style="chore_coat", hair_style="trucker_cap", glasses=False,
    stubble=True, mustache=True)
FITNESS = dict(skin="#E9B994", skin_shade="#D29C76", hair="#B8893E", hair_dark="#9C7436", outfit="#2350B8", outfit_shade="#1A3E92",
    accent="#C6F24E", tee="#C6F24E", tee_shade="#A4CE34", stripe="#F4F6FA", wall_top="#F0F2F4", wall_bot="#CBD2DA", room="gym_studio",
    outfit_style="track_jacket", hair_style="faux_hawk", glasses=False, beard=True)
LOGISTICS = dict(skin="#6E4530", skin_shade="#5A3624", hair="#16110F", outfit="#22304F", outfit_shade="#18233B",
    accent="#FF7A1A", vest="#FF7A1A", vest_shade="#DB5F0A", reflect="#E3E8EE", wall_top="#7C8A99", wall_bot="#4C5866",
    room="loading_dock", outfit_style="hi_vis_vest", hair_style="twists", glasses=False, beard=True)
INTERVIEWEE = dict(skin="#D9A882", skin_shade="#C08B64", hair="#2B1D16", hair_dark="#1A110C", outfit="#2C3A52", outfit_shade="#1F2A3D",
    accent="#B8423A", shirt="#DCE8F5", shirt_shade="#B7C9DD", wall_top="#E7ECEA", wall_bot="#B9C7C4", room="lobby",
    outfit_style="interview_suit", hair_style="textured_crop", glasses=False)
PRODUCT_MANAGER = dict(skin="#CF9C74", skin_shade="#B58158", hair="#221714", outfit="#C97B8E", outfit_shade="#A9617A",
    accent="#2F6FDB", tee="#F7F4EE", tee_shade="#D9D3C8", rib="#24324D", rib_stripe="#F2C14E", wall_top="#E4ECE3", wall_bot="#BACDBB",
    room="product_lab", outfit_style="bomber", hair_style="curtain_lob", glasses=False, earrings_stud="#F2C14E")
CONSULTANT = dict(skin="#6A3F28", skin_shade="#55301D", hair="#1A1311", outfit="#2E5A4C", outfit_shade="#22463A",
    accent="#D9A441", shell="#F4EEE3", shell_shade="#D8CFC0", wall_top="#DDE3E8", wall_bot="#AEB9C4", room="war_room",
    outfit_style="double_breasted", hair_style="box_braids", glasses="rect_gold", earrings="#D9A441")
EVENT_PLANNER = dict(skin="#B9825A", skin_shade="#9E6A44", hair="#2A1C15", hair_dark="#160F0B", outfit="#1E6B6B", outfit_shade="#155252",
    accent="#FF6B5A", tee="#23262D", tee_shade="#15171C", wall_top="#3A2D4F", wall_bot="#1C1630", room="event_venue",
    outfit_style="event_blazer", hair_style="curly_top", glasses=False, stubble=True, earpiece="#1E2026")
VIDEO_EDITOR = dict(skin="#A86E4A", skin_shade="#8E5838", hair="#3A3432", outfit="#2B2F38", outfit_shade="#1D2027",
    accent="#F28C28", tee="#ECE6DA", tee_shade="#CFC6B6", wall_top="#1F2233", wall_bot="#0E0F18", room="edit_suite",
    outfit_style="denim_jacket", hair_style="bald", glasses="clear_frame", beard=True, beard_grey=True)
LIBRARIAN = dict(skin="#EFC9A8", skin_shade="#D8AB86", hair="#7A3420", outfit="#C9962E", outfit_shade="#A87A1E",
    accent="#2E7D8C", top="#F5EFE3", stripe="#2B3A5C", wall_top="#E1EADF", wall_bot="#B3C6B6", room="branch_library",
    outfit_style="pinafore", hair_style="pencil_bun", glasses="oval_chain")
RETAIL = dict(skin="#F0C9A6", skin_shade="#D8AA84", hair="#17120F", outfit="#D8432F", outfit_shade="#B2321F",
    accent="#F2B33D", top="#263452", top_shade="#1B2640", stripe="#3A4A6E", wall_top="#F4F2EC", wall_bot="#DAD6CB",
    room="store_aisle", outfit_style="store_tabard", hair_style="half_up", glasses=False, earrings_stud="#F2B33D")
ENGINEER = dict(skin="#E6BF98", skin_shade="#CDA27A", hair="#141418", hair_dark="#2A2A30", outfit="#3C4A5C", outfit_shade="#2A3544",
    accent="#F2A93B", shirt="#9FB8CF", shirt_shade="#7F9AB4", check="#E9EEF3", wall_top="#DCE3E6", wall_bot="#AEBAC0", room="test_bay",
    outfit_style="softshell_gilet", hair_style="undercut", glasses="half_rim", stubble=True)
HOSPITALITY = dict(skin="#C48A5E", skin_shade="#A87048", hair="#1C1714", grey="#A39C95", outfit="#7A2638", outfit_shade="#5E1B2A",
    accent="#D9A93F", shirt="#F6F4EF", shirt_shade="#D9D4CA", bow="#1F2E4A", wall_top="#5A4134", wall_bot="#2A1D17", room="front_desk",
    outfit_style="waistcoat", hair_style="pompadour", glasses=False)
ADMIN_ASSISTANT = dict(skin="#6A3F2A", skin_shade="#54301F", hair="#1A1311", outfit="#1F6E5A", outfit_shade="#175646",
    accent="#E2A93B", clip="#7A4A26", wall_top="#E6E4D6", wall_bot="#BFC2AE", room="admin_office",
    outfit_style="bow_blouse", hair_style="french_twist", glasses="cat_eye", earrings="#E2A93B")
LANGUAGE_LEARNER = dict(skin="#B9805A", skin_shade="#9C6744", hair="#241814", outfit="#B5532F", outfit_shade="#8F3F22",
    accent="#E6B43C", top="#F3EDE1", stripe="#26345A", wall_top="#ECE4D6", wall_bot="#C8B9A3", room="design_studio",
    outfit_style="cord_overshirt", hair_style="wavy_headband", glasses=False, earrings_stud="#2E8C83")
MECHANIC = dict(skin="#B47A50", skin_shade="#98613C", hair="#16110F", outfit="#2F4E6E", outfit_shade="#233C55",
    accent="#E8742A", turban="#8A1F2E", turban_shade="#6A1622", tee="#2A2A30", wall_top="#DDE2E4", wall_bot="#AEB8BE", room="garage_bay",
    outfit_style="coveralls", hair_style="turban", glasses=False, beard=True, mustache=True)
HAIRDRESSER = dict(skin="#F0CBA8", skin_shade="#DDAE88", hair="#3A1E2A", hair_light="#B5566A", outfit="#C9787E", outfit_shade="#AD5F66",
    accent="#E9A23B", apron="#2B2A30", apron_shade="#1C1B20", wall_top="#F3E6DF", wall_bot="#D9BFB4", room="salon",
    outfit_style="salon_smock", hair_style="shag_bangs", glasses=False, earrings="#D9A441")
PILOT = dict(skin="#CB9B73", skin_shade="#B08058", hair="#2A1A14", outfit="#F7F8FA", outfit_shade="#D6DCE4",
    accent="#D9A93F", navy="#1C2A4A", navy_shade="#121C33", wall_top="#E3E7EC", wall_bot="#B4BEC9", room="crew_room",
    outfit_style="pilot_shirt", hair_style="low_chignon", glasses=False, earrings_stud="#F4EFE6")
POLICE = dict(skin="#F3D6C2", skin_shade="#DDB69C", hair="#B5532B", hair_light="#D9824E", outfit="#26334F", outfit_shade="#1A243A",
    accent="#C9D1DA", vest="#1D1F24", vest_shade="#121317", gold="#E3B23C", wall_top="#DCEAE7", wall_bot="#A8C2BE", room="neighbourhood_office",
    outfit_style="police_uniform", hair_style="ginger_crop", glasses=False, beard=True, freckles=True)
THERAPIST = dict(skin="#7B4A30", skin_shade="#633A24", hair="#BDB6AC", hair_dark="#8E867C", outfit="#DCCBAB", outfit_shade="#BFA984",
    accent="#C4673A", top="#4F7466", top_shade="#3D5D51", gold="#D4A94A", wall_top="#E6EADF", wall_bot="#BCC7B2", room="consulting_room",
    outfit_style="knit_cardigan", hair_style="locs_updo", glasses="thin", earrings_stud="#D4A94A")
CONSTRUCTION = dict(skin="#C68E62", skin_shade="#AB7549", hair="#2B1B14", outfit="#D7E33A", outfit_shade="#B5C11F",
    accent="#E8762B", yoke="#26324A", yoke_shade="#1A2436", tee="#2E3138", reflect="#C7CDD3", wall_top="#E4E1D6", wall_bot="#B9B3A2",
    room="site_cabin", outfit_style="site_jacket", hair_style="high_ponytail", glasses=False, earrings_stud="#E3B23C")
NONPROFIT = dict(skin="#9A6644", skin_shade="#7F5235", hair="#2A221E", hair_grey="#A8A29C", outfit="#22365C", outfit_shade="#182844",
    accent="#E9A43A", stripe="#E9A43A", collar="#F5F1E6", gold="#E9A43A", wall_top="#F3EADB", wall_bot="#D7C6A8",
    room="community_hall", outfit_style="rugby_shirt", hair_style="swept_waves", glasses="tortoise", beard=True)
WRITER = dict(skin="#DDB08A", skin_shade="#C4946E", hair="#2B2724", grey="#A9A5A0", outfit="#C08A2A", outfit_shade="#9E6F1C",
    accent="#C8323A", shirt="#7F9DC2", shirt_shade="#6384AC", wall_top="#EDE0C8", wall_bot="#C9B190", room="writing_loft",
    outfit_style="cord_blazer", hair_style="salt_pepper_tousle", glasses="tortoise_round", stubble=True)
NEW_STARTER = dict(skin="#C4865A", skin_shade="#A86C42", hair="#1B1310", outfit="#2D4E8A", outfit_shade="#213A69",
    accent="#F28C38", shirt="#F4F6F8", shirt_shade="#D3D9E0", wall_top="#EEF2EA", wall_bot="#C6D4C6", room="new_starter_desk",
    outfit_style="quarter_zip", hair_style="side_part", glasses=False)
EMAIL_WRITER = dict(skin="#A8704A", skin_shade="#8C5A38", hair="#17110F", hair_light="#4A2E22", outfit="#1E6B73", outfit_shade="#16535A",
    accent="#E0A43A", scarf="#C4473A", scarf_shade="#A33A2F", scarf_dot="#F3D27A", wall_top="#EEF0F2", wall_bot="#C7CED6", room="tile_office",
    outfit_style="tunic_scarf", hair_style="long_side_sweep", glasses="thin_black", earrings_stud="#E0A43A")
PLUMBER = dict(skin="#6E4632", skin_shade="#573424", hair="#16110F", hair_light="#3E302A", outfit="#1D6F86", outfit_shade="#16576A",
    accent="#F2A23A", wall_top="#E9D9BC", wall_bot="#BFA27C", room="van_workshop",
    outfit_style="trade_polo", hair_style="sponge_top", glasses=False, beard=True)
CREATOR = dict(skin="#E2B48A", skin_shade="#C9966C", hair="#2A1A16", hair_light="#5A3A2E", outfit="#7E9F6E", outfit_shade="#64845A",
    accent="#F2B84B", cream="#F6EFE0", wall_top="#F6EBDD", wall_bot="#E0CBB0", room="balcony_studio",
    outfit_style="creator_sweatshirt", hair_style="two_braids", glasses=False, earrings="#E2B048")
RECRUITER = dict(skin="#9A6440", skin_shade="#7E4E30", hair="#14100E", hair_light="#3A2C26", outfit="#5E9C7E", outfit_shade="#47806A",
    accent="#F2B33D", check="#E8F2EC", wall_top="#E4EAE6", wall_bot="#B9C8C0", room="depot_office",
    outfit_style="gingham_shirt", hair_style="wavy_pushback", glasses=False, mustache=True, goatee=True)
CHILDCARE = dict(skin="#F3D1B8", skin_shade="#DDB094", hair="#B5532B", hair_light="#D9774A", outfit="#4E9A5E", outfit_shade="#3B7D4A",
    accent="#F4C23C", cardigan="#9AA1AA", cardigan_shade="#7D848E", wall_top="#FFF4DF", wall_bot="#F2D9AE", room="nursery_room",
    outfit_style="polo_cardigan", hair_style="curly_bandana", glasses=False, freckles=True, earrings_stud="#F4C23C")
MUSICIAN = dict(skin="#7E4E36", skin_shade="#673D29", hair="#1C1411", hair_light="#4A3428", outfit="#5A2A55", outfit_shade="#431E40",
    accent="#E8B04B", tee="#F3EDE2", tee_shade="#D8CFC0", wall_top="#E3E9EF", wall_bot="#B3C1CE", room="piano_studio",
    outfit_style="velvet_blazer", hair_style="short_coils", glasses=False, earrings="#E2B048")
MEETINGS = dict(skin="#A26B45", skin_shade="#865434", hair="#C4BEB6", hair_dark="#8E8780", outfit="#22355E", outfit_shade="#182746",
    accent="#E8772E", tee="#F6F5F1", tee_shade="#D9D6CE", wall_top="#E9EEF0", wall_bot="#C3CED3", room="meeting_room",
    outfit_style="overshirt_tee", hair_style="bald_grey_ring", glasses=False, beard=True)
LANDSCAPER = dict(skin="#E7BF8C", skin_shade="#CCA071", hair="#141218", hair_light="#3A3642", outfit="#66753A", outfit_shade="#515E2C",
    accent="#D9567A", gilet="#C69A55", gilet_shade="#A37A3B", straw="#E6C67E", straw_shade="#C7A35C", band="#A84B2A",
    wall_top="#E6BC86", wall_bot="#C38E58", room="potting_shed", outfit_style="canvas_gilet", hair_style="sun_hat", glasses=False, earrings_stud="#E2B048")
PARAMEDIC = dict(skin="#C99A6E", skin_shade="#AE7F55", hair="#1E1612", hair_light="#4A3A30", outfit="#1F5F4A", outfit_shade="#164636",
    accent="#F2C94C", reflect="#C9D1D6", wall_top="#E8EEF0", wall_bot="#C2CFD4", room="station_crew_room",
    outfit_style="paramedic_uniform", hair_style="curly_fade", glasses=False, beard=True)
SPREADSHEET = dict(skin="#EBC3A0", skin_shade="#D3A582", hair="#B98A4A", hair_light="#E0B672", hair_dark="#8E6632", outfit="#5B6FB8", outfit_shade="#475A9C",
    accent="#F2A93B", collar="#F7F5EF", collar_shade="#D9D5CA", wall_top="#EEF1F6", wall_bot="#C9D0DE", room="ops_office",
    outfit_style="cable_jumper", hair_style="clip_lob", glasses="cat_eye", earrings_stud="#F2A93B")
CLEANER = dict(skin="#B9825A", skin_shade="#9E6A44", hair="#17130F", hair_light="#4A3E36", hair_dark="#0C0A08", outfit="#1F6F78", outfit_shade="#175860",
    accent="#F07C5A", tee="#F4EFE6", tee_shade="#D9D1C2", wall_top="#EAF2F1", wall_bot="#BFD3D1", room="cleaning_store",
    outfit_style="cleaning_tabard", hair_style="half_up_bun", glasses=False, earrings_stud="#F07C5A")
IT_SUPPORT = dict(skin="#D29C74", skin_shade="#B78059", hair="#141114", hair_light="#3C3238", outfit="#3B414D", outfit_shade="#2B303A",
    accent="#F2C230", shirt="#DDE7F2", shirt_shade="#B9C8D8", sea="#2D6F9E", wall_top="#E6ECF2", wall_bot="#BCC8D6", room="it_service_desk",
    outfit_style="sweater_headset", hair_style="swept_fringe_fade", glasses="clear_frame", stubble=True)
PRESENTER_COACH = dict(skin="#D9AB84", skin_shade="#C08F68", hair="#2A1C17", outfit="#B4553C", outfit_shade="#94432E",
    accent="#F2B84B", blouse="#F4EDE1", blouse_shade="#D9CFBF", hijab="#1F6470", hijab_shade="#164C56", hijab_light="#2E7D8A", underscarf="#EFE4D2",
    navy="#22395E", wall_top="#EEF0F3", wall_bot="#CBD2DC", room="presentation_room",
    outfit_style="rust_blazer", hair_style="hijab_wrap", glasses="thin")
CARPENTER = dict(skin="#EFC4A4", skin_shade="#D7A583", hair="#9A7448", hair_light="#C29C6A", hair_grey="#BDB6AA", outfit="#2F5B4A", outfit_shade="#244839",
    accent="#D9603B", apron="#C79A62", apron_shade="#A97E4A", green="#24483A", wall_top="#EAD7B8", wall_bot="#C8A67C", room="joinery_workshop",
    outfit_style="joiner_apron", hair_style="sandy_swept_grey", glasses=False, stubble=True, mustache=True)
TRAVEL_AGENT = dict(skin="#E2B48C", skin_shade="#C99A72", hair="#141218", hair_light="#3A3644", outfit="#D8C9AE", outfit_shade="#BBA98A",
    accent="#F28C5A", shirt="#DCE9F5", shirt_shade="#B9CCE0", navy="#1F3A5F", plum="#5B2E62", wall_top="#F1ECE3", wall_bot="#D9E4EA", room="travel_agency",
    outfit_style="agency_cardigan", hair_style="side_part_waves", glasses="rect_gold", stubble=True)
INTERIOR_DESIGNER = dict(skin="#B97F57", skin_shade="#9C6643", hair="#B9B5AF", hair_light="#ECEAE6", hair_dark="#8C8781", outfit="#93A88C", outfit_shade="#788F71",
    accent="#C8643E", top="#D9A63A", top_shade="#BE8C26", ink="#2E3A35", wall_top="#F2EADF", wall_bot="#E3D7C7", room="interiors_studio",
    outfit_style="linen_jacket", hair_style="silver_curls", glasses="geo_terracotta", earrings_stud="#C8643E")
SPORTS_COACH = dict(skin="#D8A47C", skin_shade="#BE8A62", hair="#2A1A14", hair_light="#6A4330", hair_dark="#1A100C", outfit="#1E3A5F", outfit_shade="#162C48",
    accent="#F28C28", tee="#F6F3EE", tee_shade="#D9D3C8", teal="#1C8C9C", wall_top="#EEF2F5", wall_bot="#C9D6DF", room="sports_hall",
    outfit_style="track_jacket", hair_style="curly_puff", glasses=False, earrings_stud="#1C8C9C")
BAKER = dict(skin="#6F432C", skin_shade="#59321F", hair="#15100D", hair_light="#3A2A22", outfit="#5E7FA6", outfit_shade="#4A6A90",
    accent="#C8553D", apron="#F4EFE4", apron_shade="#D9D0BE", stripe="#2F4B73", cap="#8A6A44", cap_shade="#6E5434", cap_light="#A88660",
    green="#2F5D50", wall_top="#F4E9D8", wall_bot="#E2CBA8", room="bakehouse", outfit_style="baker_apron", hair_style="flat_cap",
    glasses=False, beard=True)
TA = dict(skin="#EBC9A6", skin_shade="#D3AA84", hair="#17141A", hair_light="#3E3644", outfit="#3F7A5C", outfit_shade="#30634A",
    accent="#F2B33D", shirt="#F4F6FA", shirt_check="#3D5A8C", lanyard="#6A4C9C", sea="#4E9BC2", sand="#E9D29A",
    wall_top="#EAF2F4", wall_bot="#CFE0E3", room="group_corner", outfit_style="vneck_lanyard_cards", hair_style="curtain_fringe",
    glasses="wire_round", stubble=False)
CAREER_CHANGE = dict(skin="#F1CFAE", skin_shade="#DCB08A", hair="#1E1A1D", hair_light="#4A3F48", hair_dark="#0F0C0E",
    outfit="#6E7A4A", outfit_shade="#56603A", accent="#F28C5B", tee="#F5F0E6", stripe="#2C3E66", cork="#C9A273",
    wall_top="#2F5A63", wall_bot="#183338", room="crossroads_studio", outfit_style="utility_overshirt", hair_style="blunt_bangs_waves",
    glasses=False, earrings_stud="#F28C5B")
CABIN_CREW = dict(skin="#C68E64", skin_shade="#AB744C", hair="#2A1712", hair_light="#5C3A2C", hair_dark="#170C09",
    outfit="#1E5E6E", outfit_shade="#164854", accent="#F07A5A", blouse="#F7F5F0", gold="#D9B45A",
    wall_top="#F1E6D6", wall_bot="#DCCAB2", room="layover_room", outfit_style="crew_jacket_scarf", hair_style="side_part_bun",
    glasses=False, earrings_stud="#F7F5F0")
FASHION_DESIGNER = dict(skin="#6E4530", skin_shade="#5A3624", hair="#16100D", hair_light="#4A3428", hair_dark="#0C0807",
    outfit="#2E4A7A", outfit_shade="#22385E", accent="#EE7A5C", teal="#2A9D8F", tee="#F4EFE6",
    wall_top="#EDE3D3", wall_bot="#D6C6AC", room="design_atelier", outfit_style="indigo_smock", hair_style="braided_top_bun",
    glasses=False, earrings="#D9B45A")
CARE_WORKER = dict(skin="#A86B45", skin_shade="#8E5636", hair="#1B1413", hair_light="#3E2E29", grey="#C9C4C0",
    outfit="#2E8C8A", outfit_shade="#236E6C", accent="#E9A23B", gilet="#26324A", gilet_shade="#1B2438", fern="#4E8B5A",
    wall_top="#DCE6D8", wall_bot="#B4C6B0", room="care_round_office", outfit_style="care_tunic_gilet", hair_style="side_plait",
    glasses=True, earrings_stud="#E9C46A")
FIREFIGHTER = dict(skin="#7A4B32", skin_shade="#633A25", hair="#16110F", hair_light="#3A2E2A", outfit="#1F2B45", outfit_shade="#151E33",
    accent="#D8432F", tee="#F2F0EA", flame="#F29A2E", wall_top="#EDE6DA", wall_bot="#C9BBA6", room="fire_station_mess",
    outfit_style="station_fleece", hair_style="buzz_lineup", glasses=False, stubble=True, mustache=True)
PROPERTY_MANAGER = dict(skin="#C99772", skin_shade="#AE7D59", hair="#2A211D", hair_light="#4A3C35", hair_grey="#B8B2AC", outfit="#2E5547", outfit_shade="#22413A",
    accent="#E0A030", shirt="#CFE0F0", collar="#B98B55", wall_top="#E4E7EA", wall_bot="#B9C2CB", room="lettings_office",
    outfit_style="quilted_jacket_keys", hair_style="textured_quiff_grey", glasses="browline", beard=True, beard_grey=True)
REVIEWEE = dict(skin="#C08A5E", skin_shade="#A5714A", hair="#141113", hair_light="#3A3238", outfit="#B5573A", outfit_shade="#97452D",
    accent="#3E7C8C", knot_band="#E8B04A", wall_top="#E5ECE1", wall_bot="#C2D0BD", room="review_nook", outfit_style="knit_polo",
    hair_style="top_knot_undercut", glasses="thin_black")
LECTURER = dict(skin="#F2CDB0", skin_shade="#DDAE8E", hair="#A4472A", hair_light="#C9683F", hair_dark="#7E331E", outfit="#D9A43A", outfit_shade="#B8852A",
    blouse="#2F5B46", accent="#2F6B78", wall_top="#E4E9E6", wall_bot="#BFCBC6", room="lecturer_office", outfit_style="cardigan_blouse_lanyard",
    hair_style="shoulder_flip", glasses="tortoise_round", freckles=True, earrings_stud="#D9A43A")
PHYSIO = dict(skin="#C68B62", skin_shade="#AA714A", hair="#1E1612", hair_light="#433329", outfit="#1F7A74", outfit_shade="#17605B",
    accent="#E2725B", piping="#F4F1EA", wall_top="#EAF0EC", wall_bot="#C4D3CB", room="physio_clinic", outfit_style="physio_polo",
    hair_style="curly_crop", glasses=False, stubble=True, mustache=True, goatee=True)
TOUR_GUIDE = dict(skin="#D9A57C", skin_shade="#BF8A61", hair="#2A1B14", hair_light="#4E3628", outfit="#B8423A", outfit_shade="#963229",
    accent="#2A8C82", hat="#E0A93B", hat_shade="#C48E26", wall_top="#8FB0CF", wall_bot="#F3D6B6", room="old_town_square", outfit_style="guide_raincoat",
    hair_style="bobble_hat_waves", glasses=False, earrings_stud="#E0A93B")
HEADTEACHER = dict(skin="#5E3A28", skin_shade="#4A2C1E", hair="#1A1513", hair_light="#8E8A86", hair_grey="#C9C4BE", outfit="#2B3A55", outfit_shade="#202C42",
    accent="#D9A43A", shirt="#E4EDF6", tie="#8E2F3C", wall_top="#E8E2D6", wall_bot="#C9BFAE", room="head_office", outfit_style="suit_knit_tie",
    hair_style="salt_pepper_crop", glasses="half_rim", beard=True, beard_grey=True)
REMOTE_WORKER = dict(skin="#EFCBA6", skin_shade="#D8AD86", hair="#141217", hair_light="#3C3744", outfit="#C49A5C", outfit_shade="#A57E44",
    accent="#E8774A", collar="#EFE3CC", collar_shade="#D6C6A8", tee="#2E3440", tile="#2F5FA8", wall_top="#F4EEE4", wall_bot="#E0D2BE",
    room="lisbon_home_office", outfit_style="shawl_cardigan_headphones", hair_style="centre_part_curtain", glasses=False)
RECEPTIONIST = dict(skin="#A8714E", skin_shade="#8E5B3C", hair="#121014", hair_light="#4A4552", hair_dark="#0B0A0D", outfit="#2F5A48", outfit_shade="#22453A",
    accent="#E0A93B", teal="#2A7C74", shirt="#F7F7F4", stripe="#2B4A7A", wall_top="#D9C7B0", wall_bot="#C8B49A",
    room="warehouse_reception", outfit_style="striped_shirt_waistcoat", hair_style="finger_wave_bob", glasses=False, earrings_stud="#E0A93B")
CIVIL_SERVANT = dict(skin="#B47A56", skin_shade="#98613F", hair="#1A1414", hair_light="#3E3434", hair_dark="#0E0A0A", silver="#D4D0CC",
    outfit="#5E2A55", outfit_shade="#471F40", piping="#8C4A80", accent="#E0A93B", blouse="#E8B64A", blouse_shade="#C9962E", motif="#2F6B6A",
    lanyard="#2F6B4F", wall_top="#E3E7EA", wall_bot="#C9D0D6", room="council_policy_office", outfit_style="plum_collarless_blazer",
    hair_style="silver_streak_layers", glasses="rect_gold")
MUSEUM_OFFICER = dict(skin="#EBC2A6", skin_shade="#D4A487", hair="#D6D2CC", hair_light="#F2EFEA", hair_dark="#A9A49D",
    outfit="#4A5A6E", outfit_shade="#38465A", fleck="#8C9AAC", accent="#C9A040", shirt="#FFFFFF", check="#7FA6D1", tie="#2F5A44",
    silk="#A3302F", silk_shade="#7E2223", gold="#D9B45A", wall_top="#E6E2D8", wall_bot="#C9C2B2", room="museum_workroom",
    outfit_style="tweed_jacket_knit_tie", hair_style="silver_swept_back", glasses="wire_round", beard=True, freckles=True)
WELDER = dict(skin="#D6A07A", skin_shade="#BC8560", hair="#A4472A", hair_light="#CC6E43", hair_dark="#7A321D",
    outfit="#3A4048", outfit_shade="#2A2F36", leather="#B9824E", leather_shade="#93633A", accent="#E8A23A", sign="#2F4A3A",
    cap="#1F3A5A", cap_shade="#142840", cap_print="#E8A23A", cap_under="#D9583A", wall_top="#BCC7CF", wall_bot="#9EABB5",
    room="fab_shop", outfit_style="fr_shirt_leather_apron", hair_style="welding_cap_plait", glasses=False, earrings_stud="#C9CED4")
GAME_DEV = dict(skin="#6B4330", skin_shade="#553322", hair="#151112", hair_light="#4A3A34", outfit="#D8673F", outfit_shade="#B04F2E",
    print="#F6E7C8", tee="#F4F1EA", teal="#3FB5A8", accent="#E8774A", wall_top="#E4ECE8", wall_bot="#C2D3CD",
    room="indie_game_studio", outfit_style="camp_collar_wave_shirt", hair_style="twist_high_top", glasses="round_thick", beard=True)
BROKER = dict(skin="#E6BE98", skin_shade="#CFA27C", hair="#1B1A1F", hair_light="#3E3C44", hair_grey="#A7A6AB",
    outfit="#4F6B5A", outfit_shade="#3C5446", shirt="#CFE0F2", accent="#D9A441", sign="#24453A", wall_top="#ECE7DE", wall_bot="#D3CBBE",
    room="broker_office", outfit_style="quarter_zip_oxford", hair_style="side_part_grey_temples", glasses="browline", stubble=True)
PRESENTERS = {"insurance_broker": BROKER, "game_developer": GAME_DEV, "welder": WELDER, "museum_staff": MUSEUM_OFFICER, "civil_servant": CIVIL_SERVANT, "receptionist": RECEPTIONIST, "remote_worker": REMOTE_WORKER, "school_leader": HEADTEACHER, "tour_guide": TOUR_GUIDE, "physiotherapists": PHYSIO, "lecturer": LECTURER, "reviewee": REVIEWEE, "property_manager": PROPERTY_MANAGER, "firefighter": FIREFIGHTER, "care_worker": CARE_WORKER, "fashion_designer": FASHION_DESIGNER, "flight_attendant": CABIN_CREW, "career_change": CAREER_CHANGE, "ta": TA, "bakery_owner": BAKER, "sports_coach": SPORTS_COACH, "interior_designer": INTERIOR_DESIGNER, "travel_agent": TRAVEL_AGENT, "carpenter": CARPENTER, "presenter_coach": PRESENTER_COACH, "it_support": IT_SUPPORT, "cleaning_owner": CLEANER, "spreadsheet_worker": SPREADSHEET, "paramedic": PARAMEDIC, "landscaper": LANDSCAPER, "meetings": MEETINGS, "musician": MUSICIAN, "childcare": CHILDCARE, "recruiter": RECRUITER, "creator": CREATOR, "plumber": PLUMBER, "email_writer": EMAIL_WRITER, "new_starter": NEW_STARTER, "writer": WRITER, "nonprofit": NONPROFIT, "construction_manager": CONSTRUCTION, "therapist": THERAPIST, "police": POLICE, "pilot": PILOT, "hairdresser": HAIRDRESSER, "mechanic": MECHANIC, "language_learner": LANGUAGE_LEARNER, "admin_assistant": ADMIN_ASSISTANT, "hospitality": HOSPITALITY, "engineer": ENGINEER, "retail": RETAIL, "librarian": LIBRARIAN, "video_editor": VIDEO_EDITOR, "event_planner": EVENT_PLANNER, "consultant": CONSULTANT, "product_manager": PRODUCT_MANAGER, "interviewee": INTERVIEWEE, "logistics": LOGISTICS, "fitness_trainer": FITNESS, "farmer": FARMER, "veterinarian": VET, "translator": TRANSLATOR, "photographer": PHOTOGRAPHER, "social_worker": SOCIAL_WORKER, "project_manager": PROJECT_MANAGER, "analyst": ANALYST, "job_seeker": JOB_SEEKER, "chef": CHEF, "freelancer": FREELANCER, "electrician": ELECTRICIAN, "pharmacist": PHARMACIST, "architect": ARCHITECT, "journalist": JOURNALIST, "support": SUPPORT, "researcher": RESEARCHER, "realtor": REALTOR, "hr": HR, "sales": SALES, "designer": DESIGNER, "accountant": ACCOUNTANT, "marketer": MARKETER, "nurse": NURSE, "lawyer": LAWYER, "dentist": DENTIST, "shopowner": SHOPOWNER, "student": STUDENT, "manager": MANAGER, "teacher": TEACHER, "doctor": DOCTOR, "developer": DEVELOPER}

def _svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW*2}" height="{PH*2}" viewBox="0 0 {PW} {PH}">{body}</svg>'

def _render(body):
    png = cairosvg.svg2png(bytestring=_svg(body).encode())
    return Image.open(io.BytesIO(png)).convert("RGBA").resize((PW, PH), Image.LANCZOS)

def _monitor(x, y, w, h, seed):
    """Monitor with coloured code lines on a dark editor theme, stand down to the desk at y+h+30."""
    cols = ["#C792EA", "#82AAFF", "#7EE787", "#F78C6C", "#FFCB6B", "#89DDFF"]
    m = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#0B0D14"/><rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-12}" rx="3" fill="#1E2233"/>'
    m += f'<rect x="{x+5}" y="{y+5}" width="{w-10}" height="7" fill="#2C3148"/>'
    m += ''.join(f'<circle cx="{x+11+i*7}" cy="{y+8.5}" r="2" fill="{c}"/>' for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]))
    ly, i = y + 20, 0
    while ly < y + h - 12:
        ind = [0, 8, 8, 16, 8, 0, 8, 16][(i + seed) % 8]
        lx = x + 11 + ind
        for k in range(1 + (i + seed) % 3):
            lw = 8 + ((i * 7 + k * 5 + seed * 3) % 5) * 5
            if lx + lw > x + w - 10: break
            m += f'<rect x="{lx}" y="{ly}" width="{lw}" height="4" rx="2" fill="{cols[(i * 2 + k + seed) % 6]}"/>'
            lx += lw + 4
        ly += 8; i += 1
    cx = x + w // 2
    m += f'<rect x="{cx-6}" y="{y+h}" width="12" height="24" fill="#0B0D14"/><rect x="{cx-17}" y="{y+h+22}" width="34" height="8" rx="3" fill="#0B0D14"/>'
    return m

def _tooth(cx, cy, k, fill, stroke="none", sw=0):
    """Generic molar outline centred at (cx, cy), scaled by k."""
    d = "M-20 -18 Q-22 -32 -10 -31 Q0 -26 10 -31 Q22 -32 20 -18 Q20 0 14 6 L10 30 Q6 35 3 28 L0 12 L-3 28 Q-6 35 -10 30 L-14 6 Q-20 0 -20 -18 Z"
    return f'<path d="{d}" transform="translate({cx} {cy}) scale({k})" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

def backdrop(c):
    if c["room"] == "broker_office":
        return _broker_office(c)
    if c["room"] == "indie_game_studio":
        return _indie_game_studio(c)
    if c["room"] == "fab_shop":
        return _fab_shop(c)
    if c["room"] == "museum_workroom":
        return _museum_workroom(c)
    if c["room"] == "council_policy_office":
        return _council_policy_office(c)
    if c["room"] == "warehouse_reception":
        return _warehouse_reception(c)
    if c["room"] == "lisbon_home_office":
        return _lisbon_home_office(c)
    if c["room"] == "head_office":
        return _head_office(c)
    if c["room"] == "old_town_square":
        return _old_town_square(c)
    if c["room"] == "physio_clinic":
        return _physio_clinic(c)
    if c["room"] == "lecturer_office":
        return _lecturer_office(c)
    if c["room"] == "review_nook":
        return _review_nook(c)
    if c["room"] == "design_atelier":
        return _design_atelier(c)
    if c["room"] == "lettings_office":
        return _lettings_office(c)
    if c["room"] == "fire_station_mess":
        return _fire_station_mess(c)
    if c["room"] == "care_round_office":
        return _care_round_office(c)
    if c["room"] == "layover_room":
        return _layover_room(c)
    if c["room"] == "crossroads_studio":
        return _crossroads_studio(c)
    if c["room"] == "group_corner":
        return _group_corner(c)
    if c["room"] == "bakehouse":
        return _bakehouse(c)
    if c["room"] == "sports_hall":
        return _sports_hall(c)
    if c["room"] == "interiors_studio":
        return _interiors_studio(c)
    if c["room"] == "travel_agency":
        return _travel_agency(c)
    if c["room"] == "joinery_workshop":
        return _joinery_workshop(c)
    if c["room"] == "presentation_room":
        return _presentation_room(c)
    if c["room"] == "it_service_desk":
        return _it_service_desk(c)
    if c["room"] == "cleaning_store":
        return _cleaning_store(c)
    if c["room"] == "ops_office":
        return _ops_office(c)
    if c["room"] == "station_crew_room":
        return _station_crew_room(c)
    if c["room"] == "potting_shed":
        return _potting_shed(c)
    if c["room"] == "meeting_room":
        a = c["accent"]; o = c["outfit"]
        glow = '<circle cx="220" cy="230" r="170" fill="#FFFFFF" opacity="0.22"/>'
        # glass wall onto the open office (left): soft blurred desks and colleagues, frosted band with dots
        gl = ('<defs><linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#DDEBF2"/><stop offset="1" stop-color="#B9D0DC"/></linearGradient>'
              '<filter id="blurOff" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>'
              '<rect x="0" y="0" width="124" height="290" fill="url(#glass)"/>'
              '<g filter="url(#blurOff)" opacity="0.75">'
              '<rect x="6" y="196" width="104" height="10" fill="#9C8A74"/><rect x="12" y="206" width="6" height="40" fill="#7E8A96"/><rect x="96" y="206" width="6" height="40" fill="#7E8A96"/>'
              '<rect x="18" y="170" width="30" height="22" rx="2" fill="#3A4656"/><rect x="66" y="172" width="28" height="20" rx="2" fill="#3A4656"/>'
              '<circle cx="34" cy="150" r="9" fill="#6A4A38"/><path d="M20 196 Q34 160 48 196 Z" fill="#C8574A"/>'
              '<circle cx="84" cy="146" r="9" fill="#2E2420"/><path d="M70 196 Q84 156 98 196 Z" fill="#4A7FB0"/>'
              '<rect x="104" y="96" width="14" height="60" rx="7" fill="#5E9C6A"/><circle cx="111" cy="96" r="12" fill="#6FB07A"/>'
              '<rect x="10" y="40" width="96" height="30" rx="3" fill="#F0F4F7"/><rect x="16" y="46" width="40" height="5" rx="2" fill="#9AA6B2"/><rect x="16" y="56" width="62" height="5" rx="2" fill="#C2CBD3"/></g>'
              '<path d="M0 0 L124 0 L124 290 L0 290 Z" fill="#FFFFFF" opacity="0.12"/>'
              '<path d="M14 20 L60 120 M40 14 L96 132" stroke="#FFFFFF" stroke-width="5" opacity="0.35" stroke-linecap="round"/>'
              '<rect x="0" y="118" width="124" height="20" fill="#F4F8FA" opacity="0.85"/>'
              + ''.join(f'<circle cx="{x}" cy="128" r="2.4" fill="{o}" opacity="0.55"/>' for x in range(8, 124, 10))
              + '<rect x="120" y="0" width="8" height="290" fill="#5E6670"/><rect x="58" y="0" width="4" height="290" fill="#7A838E"/>')
        # sign: a kestrel in flight and the room name (top centre)
        top = (f'<rect x="146" y="26" width="150" height="58" rx="10" fill="#FFFFFF" stroke="{o}" stroke-width="3"/>'
               f'<g transform="translate(170 54)"><path d="M-14 -2 Q-6 -10 0 -3 Q6 -12 16 -8 Q8 -4 4 2 L10 8 L0 5 L-6 9 L-3 2 Q-10 2 -14 -2 Z" fill="{a}"/><circle cx="-10" cy="-2" r="1" fill="#FFFFFF"/></g>'
               f'<text x="232" y="52" font-family="Inter" font-weight="800" font-size="12.5" fill="{o}" text-anchor="middle" letter-spacing="0.5">KESTREL</text>'
               f'<text x="232" y="64" font-family="Inter" font-weight="800" font-size="7" fill="{a}" text-anchor="middle" letter-spacing="2.6">CYCLES</text>'
               '<text x="232" y="76" font-family="Inter" font-weight="600" font-size="5.6" fill="#6A7480" text-anchor="middle" letter-spacing="1.6">ROOM 2 · TUESDAY</text>')
        # whiteboard: the seven-item agenda (right)
        bd = ('<rect x="322" y="16" width="116" height="140" rx="4" fill="#9AA4AE"/><rect x="326" y="20" width="108" height="132" rx="2" fill="#FDFDFB"/>'
              f'<text x="380" y="34" font-family="Inter" font-weight="800" font-size="8" fill="{o}" text-anchor="middle" letter-spacing="1">AGENDA</text>'
              f'<path d="M346 38 Q380 42 414 37" stroke="{a}" stroke-width="2" fill="none" stroke-linecap="round"/>')
        items = ("NEED IT?", "AGENDA", "CONSENT", "NOTES", "RECAP", "ACTIONS", "FIX IT")
        for k, name in enumerate(items):
            y = 52 + k * 14
            col = "#3C7FB8" if k < 4 else (a if k == 4 else "#8A939C")
            bd += f'<text x="334" y="{y}" font-family="Inter" font-weight="800" font-size="7" fill="{col}">{k + 1}</text>'
            bd += f'<text x="344" y="{y}" font-family="Inter" font-weight="800" font-size="6.6" fill="{col}">{name}</text>'
            if k < 4: bd += f'<path d="M408 {y - 4} l2.5 3 l5 -7" stroke="#4E8A4E" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            if k == 4: bd += f'<path d="M406 {y - 3} l10 0 m-4 -3.5 l4 3.5 l-4 3.5" stroke="{a}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        bd += '<rect x="348" y="151" width="64" height="5" rx="2" fill="#7E8892"/><rect x="356" y="149" width="10" height="3" rx="1" fill="#C8505A"/><rect x="370" y="149" width="10" height="3" rx="1" fill="#3C7FB8"/>'
        # cargo bike launch poster (right, under the board)
        pst = ('<g transform="rotate(-2 386 214)"><rect x="342" y="166" width="88" height="86" rx="2" fill="#F6EEDC"/>'
               f'<rect x="342" y="170" width="88" height="20" fill="{o}"/>'
               '<text x="386" y="180" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">THE HAULER</text>'
               f'<text x="386" y="187" font-family="Inter" font-weight="700" font-size="4.4" fill="{a}" text-anchor="middle" letter-spacing="1.2">CARGO BIKE</text>'
               '<circle cx="358" cy="232" r="9" fill="none" stroke="#2B2F36" stroke-width="2.4"/><circle cx="412" cy="231" r="10" fill="none" stroke="#2B2F36" stroke-width="2.4"/>'
               f'<rect x="350" y="206" width="28" height="16" rx="2" fill="{a}"/><path d="M350 212 L378 212" stroke="#FFFFFF" stroke-width="1" opacity="0.6"/>'
               f'<path d="M358 232 L366 222 L398 222 L412 231 M398 222 L392 208 M388 208 L398 208 M398 222 L402 210 L408 208" stroke="{o}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               '<text x="386" y="248" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B2F36" text-anchor="middle" letter-spacing="1">SPRING LAUNCH</text></g>'
               '<circle cx="386" cy="172" r="2.6" fill="#C8505A"/>')
        # table
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#C9AE8A"/><rect x="0" y="284" width="{PW}" height="10" fill="#DCC3A0"/><rect x="0" y="294" width="{PW}" height="4" fill="#AE9270"/>')
        # conference speaker puck and a one-page pre-read (left)
        lft = ('<g transform="rotate(-5 40 270)"><rect x="12" y="252" width="54" height="34" fill="#FFFFFF" stroke="#D3D7DC" stroke-width="1"/>'
               f'<text x="16" y="260" font-family="Inter" font-weight="800" font-size="4.4" fill="{o}">PRE-READ</text>'
               + ''.join(f'<rect x="16" y="{264 + i*4.4:.1f}" width="{44 - (i*9) % 16}" height="2" rx="1" fill="#A4ACB5"/>' for i in range(5))
               + '</g>'
               '<ellipse cx="96" cy="280" rx="26" ry="8" fill="#2A2E35"/><rect x="70" y="272" width="52" height="8" fill="#2A2E35"/><ellipse cx="96" cy="272" rx="26" ry="8" fill="#3A3F48"/>'
               '<ellipse cx="96" cy="272" rx="18" ry="5" fill="none" stroke="#5BC0EB" stroke-width="1.6" opacity="0.9"/><circle cx="96" cy="272" r="2" fill="#5BC0EB"/>')
        # laptop with the recap draft and a kestrel mug (right)
        rgt = ('<path d="M338 286 L346 254 L410 254 L404 286 Z" fill="#3A3F48"/><path d="M342 282 L349 258 L406 258 L400 282 Z" fill="#F6F7F9"/>'
               f'<path d="M347.8 262 L405 262 L406 258 L349 258 Z" fill="{o}"/>'
               '<text x="352" y="261.4" font-family="Inter" font-weight="800" font-size="3.4" fill="#FFFFFF">RECAP · DRAFT</text>'
               + ''.join(f'<rect x="{352 - i*0.9:.1f}" y="{266 + i*4}" width="{34 - i*6}" height="1.8" rx="0.9" fill="#9AA1AA"/>' for i in range(3))
               + f'<rect x="{372}" y="276" width="24" height="4" rx="1.2" fill="{a}"/><text x="384" y="279" font-family="Inter" font-weight="800" font-size="2.6" fill="#FFFFFF" text-anchor="middle">CHECK FIRST</text>'
               '<rect x="330" y="284" width="84" height="4" rx="1.5" fill="#2A2E35"/>'
               f'<rect x="416" y="258" width="18" height="27" rx="3" fill="{a}"/><path d="M434 264 Q441 270 434 278" stroke="{a}" stroke-width="3.5" fill="none"/>'
               '<path d="M419 270 Q423 266 425 269 Q428 265 432 267 Q428 269 426 272 Z" fill="#FFFFFF"/>'
               '<path d="M421 254 q-3 -5 0 -9 M429 254 q-3 -5 0 -9" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.6" stroke-linecap="round"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{gl}{top}{bd}{pst}{desk}{lft}{rgt}'''
    if c["room"] == "piano_studio":
        a = c["accent"]; o = c["outfit"]
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.28"/>'
        # window at dusk onto the harbour, fairy lights draped along the top (left)
        win = ('<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5C6FA8"/><stop offset="0.65" stop-color="#E9A77E"/><stop offset="1" stop-color="#F6CE92"/></linearGradient></defs>'
               '<rect x="6" y="20" width="112" height="104" rx="5" fill="#FFFFFF"/><rect x="12" y="26" width="100" height="92" rx="2" fill="url(#dusk)"/>'
               '<rect x="12" y="92" width="100" height="26" fill="#3E4E78"/>'
               '<path d="M12 92 L12 80 L24 80 L24 74 L34 74 L34 84 L46 84 L46 70 L54 70 L54 86 L66 86 L66 92 Z" fill="#2E3A5C"/>'
               '<path d="M86 92 L86 66 L92 62 L98 66 L98 92 Z" fill="#2E3A5C"/><circle cx="92" cy="66" r="2.6" fill="#FFE08A"/>'
               + ''.join(f'<rect x="{x}" y="{y}" width="2.6" height="2.6" fill="#FFE08A"/>' for x, y in ((18, 84), (28, 78), (40, 88), (50, 76), (58, 89)))
               + ''.join(f'<path d="M{x} 97 L{x} {104 + (x % 3) * 3}" stroke="#FFD27A" stroke-width="2" opacity="0.7" stroke-dasharray="2 2"/>' for x in (20, 29, 41, 51, 92))
               + '<circle cx="40" cy="44" r="7" fill="#FFF1CC" opacity="0.85"/>'
               '<path d="M62 26 L62 118 M12 72 L112 72" stroke="#FFFFFF" stroke-width="4"/>')
        fl = '<path d="M2 22 Q32 40 62 24 Q92 40 122 22" stroke="#4A4A4A" stroke-width="1.2" fill="none"/>'
        for k in range(11):
            t = k / 10; x = 2 + t * 120
            u = (t * 2) % 1; y = 22 + 16 * 4 * u * (1 - u) * 0.95 + (2 if 0.45 < t < 0.55 else 0)
            fl += f'<circle cx="{x:.0f}" cy="{y + 3:.0f}" r="4.5" fill="#FFE7A0" opacity="0.35"/><circle cx="{x:.0f}" cy="{y + 3:.0f}" r="2.2" fill="#FFD66B"/>'
        # upright piano with sheet music on the stand, a metronome and a little fern on the lid (left)
        wd = "#4A2C21"; wl = "#5E3A2C"
        pno = (f'<rect x="0" y="136" width="128" height="160" fill="{wd}"/><rect x="0" y="132" width="132" height="8" rx="2" fill="{wl}"/>'
               f'<rect x="6" y="146" width="116" height="52" rx="3" fill="{wl}"/>'
               '<rect x="10" y="192" width="108" height="6" fill="#3A2219"/>'
               '<g transform="rotate(-3 40 172)"><rect x="18" y="152" width="44" height="40" fill="#FBF8F0"/>'
               + ''.join(f'<path d="M22 {160 + i*9} L58 {160 + i*9}" stroke="#9A9A9A" stroke-width="0.6"/><path d="M22 {162 + i*9} L58 {162 + i*9}" stroke="#9A9A9A" stroke-width="0.6"/>' for i in range(4))
               + ''.join(f'<circle cx="{26 + j*7}" cy="{159 + (j*5) % 6 + i*9}" r="1.6" fill="#26282E"/>' for i in range(4) for j in range(5))
               + '<text x="40" y="157.5" font-family="Inter" font-weight="800" font-size="3.6" fill="#26282E" text-anchor="middle">HARBOUR LIGHTS</text></g>'
               '<g transform="rotate(2 86 172)"><rect x="64" y="154" width="42" height="38" fill="#F4EEDF"/>'
               + ''.join(f'<path d="M68 {162 + i*8} L102 {162 + i*8}" stroke="#A8A29A" stroke-width="0.6"/>' for i in range(4))
               + ''.join(f'<circle cx="{71 + j*7}" cy="{160 + (j*3) % 5 + i*8}" r="1.5" fill="#26282E"/>' for i in range(4) for j in range(5))
               + '</g>'
               '<rect x="0" y="204" width="128" height="6" fill="#2A1812"/>'
               '<rect x="0" y="210" width="126" height="22" fill="#FBFAF6"/>'
               + ''.join(f'<path d="M{x} 210 L{x} 232" stroke="#C9C4BA" stroke-width="0.8"/>' for x in range(9, 126, 9))
               + ''.join(f'<rect x="{x - 2.6:.1f}" y="210" width="5.2" height="13" rx="0.8" fill="#1E1A1A"/>' for i, x in enumerate(range(9, 126, 9)) if i % 7 not in (2, 6))
               + f'<rect x="0" y="232" width="128" height="6" fill="{wl}"/><rect x="0" y="238" width="128" height="58" fill="{wd}"/>'
               f'<rect x="12" y="248" width="104" height="32" rx="3" fill="none" stroke="{wl}" stroke-width="2"/>')
        # metronome on the lid
        pno += ('<path d="M92 132 L102 94 L112 94 L122 132 Z" fill="#7A4A30"/><path d="M96 132 L104 102 L110 102 L118 132 Z" fill="#E9DCC2"/>'
                '<path d="M107 126 L100 100" stroke="#3A2A22" stroke-width="1.8" stroke-linecap="round"/><rect x="99" y="106" width="5" height="4" rx="1" fill="' + a + '" transform="rotate(-15 101 108)"/>'
                + ''.join(f'<path d="M{105 - k*0.2:.1f} {108 + k*4} l4 0" stroke="#9A8A70" stroke-width="0.6"/>' for k in range(5)))
        # small fern in a pot on the lid
        pno += '<path d="M22 132 L24 118 L46 118 L48 132 Z" fill="#C46E4A"/><rect x="21" y="116" width="28" height="4" rx="1" fill="#D9825C"/>'
        for ang in (-60, -30, 0, 30, 60):
            pno += (f'<g transform="rotate({ang} 35 116)"><path d="M35 116 Q33 100 35 86" stroke="#4E8A4E" stroke-width="1.6" fill="none"/>'
                    + ''.join(f'<ellipse cx="{35 + side*4}" cy="{110 - i*5}" rx="3.4" ry="1.6" fill="#62A55E" transform="rotate({side*30} {35 + side*4} {110 - i*5})"/>' for i in range(5) for side in (-1, 1))
                    + '</g>')
        # studio sign: fern frond and a note (top centre)
        top = (f'<rect x="146" y="28" width="148" height="56" rx="10" fill="#FBF6EC" stroke="{o}" stroke-width="3"/>'
               '<path d="M162 76 C158 62 160 48 170 38" stroke="#4E8A4E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
               + ''.join(f'<ellipse cx="{163 + i*1.4 + side*4:.1f}" cy="{70 - i*6.2:.1f}" rx="3.6" ry="1.5" fill="#62A55E" transform="rotate({side*35} {163 + i*1.4 + side*4:.1f} {70 - i*6.2:.1f})"/>' for i in range(5) for side in (-1, 1))
               + f'<ellipse cx="278" cy="70" rx="5" ry="3.8" fill="{o}" transform="rotate(-20 278 70)"/><path d="M282.5 69 L282.5 42 Q286 48 291 50" stroke="{o}" stroke-width="2" fill="none" stroke-linecap="round"/>'
               f'<text x="221" y="52" font-family="Inter" font-weight="800" font-size="12" fill="{o}" text-anchor="middle" letter-spacing="0.6">FERN STREET</text>'
               f'<text x="221" y="68" font-family="Inter" font-weight="700" font-size="7" fill="#4E8A4E" text-anchor="middle" letter-spacing="2.4">PIANO STUDIO</text>')
        # whiteboard: this week's plan (right)
        bd = ('<rect x="324" y="20" width="112" height="118" rx="4" fill="#9AA4AE"/><rect x="328" y="24" width="104" height="110" rx="2" fill="#FDFDFB"/>'
              f'<text x="380" y="38" font-family="Inter" font-weight="800" font-size="8" fill="{o}" text-anchor="middle" letter-spacing="1">THIS WEEK</text>'
              f'<path d="M346 42 Q380 46 414 41" stroke="{a}" stroke-width="2" fill="none" stroke-linecap="round"/>')
        rows = (("PRACTICE", "#3C7FB8", True), ("LESSON PREP", "#4E8A4E", True), ("SET LIST", "#C8505A", False), ("SAT · GIG", o, False))
        for k, (name, col, done) in enumerate(rows):
            y = 56 + k * 20
            bd += f'<rect x="336" y="{y - 7}" width="9" height="9" rx="1.5" fill="none" stroke="{col}" stroke-width="1.6"/>'
            if done: bd += f'<path d="M337.5 {y - 3} l2.5 3 l5 -7" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            bd += f'<text x="351" y="{y + 1}" font-family="Inter" font-weight="800" font-size="7" fill="{col}">{name}</text>'
        bd += f'<path d="M{416} {108} l1.8 3.8 l4.2 0.5 l-3.1 2.9 l0.8 4.1 l-3.7 -2 l-3.7 2 l0.8 -4.1 l-3.1 -2.9 l4.2 -0.5 Z" fill="{a}"/>'
        bd += '<rect x="348" y="133" width="64" height="5" rx="2" fill="#7E8892"/><rect x="356" y="131" width="10" height="3" rx="1" fill="#C8505A"/><rect x="370" y="131" width="10" height="3" rx="1" fill="#3C7FB8"/>'
        # gig poster: Harbour Lights, Saturday, The Lantern Rooms (right, under the board)
        pst = ('<g transform="rotate(2 384 194)"><rect x="338" y="148" width="92" height="92" rx="2" fill="#1F2A4A"/>'
               '<path d="M338 226 Q384 220 430 226 L430 240 L338 240 Z" fill="#2B3B66"/>'
               + ''.join(f'<circle cx="{x}" cy="226" r="2" fill="#FFE08A"/><path d="M{x} 230 L{x} {234 + (x % 3) * 2}" stroke="{a}" stroke-width="2" opacity="0.8" stroke-dasharray="2 1.5"/>' for x in (348, 360, 372, 396, 408, 420))
               + '<circle cx="384" cy="164" r="10" fill="#FFE08A" opacity="0.25"/>'
               f'<path d="M379 154 L389 154 L391 157 L377 157 Z" fill="{a}"/><rect x="378" y="157" width="12" height="14" rx="3" fill="#FFD66B"/><rect x="377" y="171" width="14" height="2.6" rx="1" fill="{a}"/><path d="M384 150 L384 154" stroke="{a}" stroke-width="1.4"/>'
               '<text x="384" y="197" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.4">HARBOUR</text>'
               '<text x="384" y="208" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.4">LIGHTS</text>'
               f'<text x="384" y="185" font-family="Inter" font-weight="800" font-size="7" fill="{a}" text-anchor="middle" letter-spacing="1">SAT</text>'
               f'<text x="384" y="219" font-family="Inter" font-weight="800" font-size="6.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.3">THE LANTERN ROOMS</text>'
               '<circle cx="384" cy="151" r="0" fill="none"/></g><circle cx="386" cy="149" r="2.6" fill="#C8505A"/>')
        # desk
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#B98B62"/><rect x="0" y="284" width="{PW}" height="10" fill="#D2A67C"/><rect x="0" y="294" width="{PW}" height="4" fill="#9C7250"/>')
        # tablet on a stand with a practice plan, and a mug with a note (right)
        tab = ('<path d="M366 284 L376 252 L380 252 L372 284 Z" fill="#5A606A"/>'
               '<rect x="348" y="244" width="62" height="42" rx="4" fill="#26282E" transform="rotate(-4 379 265)"/>'
               '<g transform="rotate(-4 379 265)"><rect x="352" y="248" width="54" height="34" rx="2" fill="#F6F7F9"/>'
               f'<rect x="352" y="248" width="54" height="7" fill="{o}"/><text x="356" y="253.6" font-family="Inter" font-weight="800" font-size="4.2" fill="#FFFFFF">PRACTICE PLAN</text>'
               + ''.join(f'<rect x="356" y="{259 + i*6}" width="4" height="4" rx="1" fill="{("#3C7FB8", "#4E8A4E", "#C8505A")[i]}"/><rect x="363" y="{260 + i*6}" width="{36 - i*7}" height="2" rx="1" fill="#9AA1AA"/>' for i in range(3))
               + '</g>'
               f'<rect x="414" y="256" width="18" height="28" rx="3" fill="{o}"/><path d="M432 262 Q440 268 432 277" stroke="{o}" stroke-width="3.5" fill="none"/>'
               '<ellipse cx="421" cy="273" rx="2.8" ry="2.1" fill="#FFFFFF" transform="rotate(-20 421 273)"/><path d="M423.6 272.4 L423.6 263 Q425 265 427.5 266" stroke="#FFFFFF" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
               '<path d="M419 252 q-3 -5 0 -9 M427 252 q-3 -5 0 -9" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.6" stroke-linecap="round"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{fl}{top}{pno}{bd}{pst}{desk}{tab}'''
    if c["room"] == "nursery_room":
        a = c["accent"]; o = c["outfit"]
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.3"/>'
        # window onto the nursery garden, paper ladybirds stuck on the glass (left)
        win = ('<rect x="6" y="40" width="116" height="170" rx="6" fill="#FFFFFF"/><rect x="12" y="46" width="104" height="158" rx="3" fill="#BFE3F2"/>'
               '<rect x="12" y="150" width="104" height="54" fill="#8CC56B"/><path d="M12 160 Q40 148 70 158 T116 152 L116 204 L12 204 Z" fill="#74B257"/>'
               '<circle cx="96" cy="70" r="12" fill="#FFE07A"/>'
               '<rect x="32" y="112" width="8" height="44" fill="#8A5A3C"/><circle cx="36" cy="104" r="22" fill="#5FA14E"/><circle cx="24" cy="116" r="14" fill="#5FA14E"/><circle cx="50" cy="114" r="14" fill="#6BB05A"/>'
               '<path d="M78 178 c0 -10 16 -10 16 0 Z" fill="#C88A5A"/><path d="M80 178 c2 -6 10 -6 12 0" stroke="#8A5A3C" stroke-width="1.5" fill="none"/><path d="M94 176 l6 0" stroke="#A8B07A" stroke-width="3" stroke-linecap="round"/>'
               '<path d="M64 46 L64 204 M12 125 L116 125" stroke="#FFFFFF" stroke-width="5"/>')
        for x, y, r in ((26, 64, 0), (84, 104, 20), (52, 186, -15)):
            win += (f'<g transform="rotate({r} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="9" ry="10" fill="#E2463A"/><circle cx="{x}" cy="{y-10}" r="4.5" fill="#26282E"/>'
                    f'<path d="M{x} {y-8} L{x} {y+10}" stroke="#26282E" stroke-width="1.4"/>'
                    f'<circle cx="{x-4}" cy="{y-1}" r="2" fill="#26282E"/><circle cx="{x+4}" cy="{y+3}" r="2" fill="#26282E"/><circle cx="{x-3}" cy="{y+6}" r="1.6" fill="#26282E"/></g>')
        # bunting and the room sign with a caterpillar (top centre)
        flags = ('#E2463A', a, '#4E9A5E', '#5FA8D3', '#E98BB0')
        top = '<path d="M130 18 Q220 40 310 18" stroke="#8A6A4A" stroke-width="1.6" fill="none"/>'
        for k in range(9):
            x = 138 + k * 20; y = 18 + 22 * (1 - ((x - 220) / 90) ** 2) * 0.9
            top += f'<path d="M{x-7:.0f} {y:.0f} L{x+7:.0f} {y+1:.0f} L{x:.0f} {y+14:.0f} Z" fill="{flags[k % 5]}"/>'
        top += (f'<rect x="146" y="50" width="148" height="44" rx="10" fill="{o}"/>'
                + ''.join(f'<circle cx="{162 + j*9}" cy="{64 + (2 if j % 2 else -2)}" r="5.5" fill="{("#A6D66F", "#8CC56B")[j % 2]}"/>' for j in range(4))
                + '<circle cx="196" cy="61" r="6.5" fill="#A6D66F"/><circle cx="198" cy="59" r="1.4" fill="#26282E"/><path d="M196 55 l-2 -5 M199 55 l2 -5" stroke="#26282E" stroke-width="1.2"/>'
                f'<text x="252" y="66" font-family="Inter" font-weight="800" font-size="8.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">CATERPILLAR</text>'
                f'<text x="252" y="78" font-family="Inter" font-weight="700" font-size="5" fill="{a}" text-anchor="middle" letter-spacing="1">ROOM · WILLOWBROOK</text>'
                f'<text x="220" y="88" font-family="Inter" font-weight="600" font-size="4.4" fill="#E4F2E6" text-anchor="middle" letter-spacing="1.2">TOPIC: MINI BEASTS</text>')
        # cork noticeboard, one pinned card per scene (right)
        bd = ('<rect x="320" y="30" width="116" height="200" rx="4" fill="#A7764A"/><rect x="325" y="35" width="106" height="190" rx="2" fill="#D9A866"/>'
              + ''.join(f'<circle cx="{330 + (k*37) % 100}" cy="{40 + (k*23) % 180}" r="1.2" fill="#B8864E"/>' for k in range(40))
              + '<text x="378" y="46" font-family="Inter" font-weight="800" font-size="5.6" fill="#5A3A1E" text-anchor="middle" letter-spacing="1">OUR BOARD</text>')
        cards = (("TOPIC WEB", "#FFF6D8", -3), ("ACTIVITIES", "#DFF1D8", 2), ("NEWSLETTER", "#FFFFFF", 2), ("LANGUAGES", "#DDEEF8", -2), ("ROTA", "#FBE0E6", -2), ("MY LEARNING", "#FFE7B8", 3))
        pins = ('#E2463A', '#4E9A5E', '#5FA8D3', a, '#E98BB0', '#E2463A')
        for k, (name, col, rot) in enumerate(cards):
            x = 330 + (k % 2) * 52; y = 54 + (k // 2) * 56
            hl = (k == 5)
            bd += (f'<g transform="rotate({rot} {x+23} {y+24})"><rect x="{x}" y="{y}" width="46" height="48" fill="{col}" stroke="{a if hl else "none"}" stroke-width="1.6"/>'
                   f'<text x="{x+23}" y="{y+11}" font-family="Inter" font-weight="800" font-size="{4.4 if len(name) > 9 else 4.8}" fill="#3A3F48" text-anchor="middle">{name}</text>'
                   + ''.join(f'<rect x="{x+6}" y="{y+17+i*7}" width="{34 - (i % 2) * 10}" height="2" fill="#000000" opacity="0.18"/>' for i in range(4))
                   + f'<circle cx="{x+23}" cy="{y+2}" r="3" fill="{pins[k]}"/></g>')
        # topic web doodle on the first card, a ladybird on the second
        bd += ('<circle cx="353" cy="80" r="4" fill="none" stroke="#E2463A" stroke-width="1"/>')
        # low shelf / table
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#D8B88A"/><rect x="0" y="284" width="{PW}" height="10" fill="#E9CFA4"/><rect x="0" y="294" width="{PW}" height="4" fill="#BF9C6C"/>')
        # tuff tray with toy mini beasts and a magnifying glass (left)
        tray = ('<ellipse cx="60" cy="278" rx="62" ry="14" fill="#26282E"/><ellipse cx="60" cy="275" rx="56" ry="10" fill="#3A3D45"/>'
                '<path d="M20 276 Q40 268 60 276 T100 274" stroke="#7A5A3A" stroke-width="5" fill="none" opacity="0.8"/>'
                '<ellipse cx="34" cy="272" rx="6" ry="5" fill="#E2463A"/><circle cx="34" cy="267" r="2.6" fill="#26282E"/>'
                '<path d="M76 272 q4 -6 8 0 q4 -6 8 0" stroke="#A6D66F" stroke-width="4" fill="none" stroke-linecap="round"/>'
                '<path d="M52 278 c0 -8 12 -8 12 0 Z" fill="#C88A5A"/>'
                '<circle cx="74" cy="252" r="11" fill="#DDEFF8" fill-opacity="0.7" stroke="#2F6FB3" stroke-width="3"/><path d="M82 260 L96 272" stroke="#2F6FB3" stroke-width="5" stroke-linecap="round"/>')
        # locked drawer unit and a caterpillar mug (right)
        lk = ('<rect x="336" y="236" width="70" height="52" rx="3" fill="#F2F0EA" stroke="#C9C3B6" stroke-width="1.5"/>'
              '<rect x="342" y="242" width="58" height="18" rx="2" fill="#E6E1D6"/><rect x="342" y="264" width="58" height="18" rx="2" fill="#E6E1D6"/>'
              '<rect x="364" y="250" width="14" height="3" rx="1.5" fill="#9AA1AA"/>'
              '<path d="M367 270 v-3 a4 4 0 0 1 8 0 v3" stroke="#5A6070" stroke-width="1.8" fill="none"/><rect x="364" y="270" width="14" height="10" rx="1.5" fill="#5A6070"/><circle cx="371" cy="275" r="1.4" fill="#F2F0EA"/>'
              f'<rect x="412" y="256" width="20" height="28" rx="3" fill="{a}"/><path d="M432 262 Q441 268 432 278" stroke="{a}" stroke-width="3.5" fill="none"/>'
              + ''.join(f'<circle cx="{416 + j*4}" cy="{270 + (1 if j % 2 else -1)}" r="2.4" fill="#4E9A5E"/>' for j in range(3)))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{top}{bd}{desk}{tray}{lk}'''
    if c["room"] == "depot_office":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.25"/>'
        # glass partition onto the workshop: a green bus raised on a yellow lift (left)
        win = ('<rect x="4" y="22" width="118" height="214" rx="3" fill="#5E6670"/><rect x="9" y="27" width="108" height="204" fill="#9FB0BC"/>'
               '<rect x="9" y="27" width="108" height="30" fill="#7C8A96"/>'
               + ''.join(f'<rect x="{x}" y="29" width="14" height="6" rx="1" fill="#F4F1DE" opacity="0.9"/>' for x in (16, 52, 88))
               + '<rect x="9" y="186" width="108" height="45" fill="#6E7680"/><path d="M9 200 L117 200" stroke="#F2C230" stroke-width="2" stroke-dasharray="6 4"/>'
               '<rect x="20" y="150" width="8" height="40" fill="#F2C230"/><rect x="98" y="150" width="8" height="40" fill="#F2C230"/><rect x="14" y="146" width="98" height="6" fill="#D9A51E"/>'
               f'<rect x="10" y="86" width="106" height="58" rx="7" fill="{o}"/><rect x="10" y="126" width="106" height="8" fill="{sh}"/>'
               + ''.join(f'<rect x="{x}" y="94" width="18" height="18" rx="2" fill="#2E3B44"/><rect x="{x+2}" y="96" width="6" height="14" fill="#FFFFFF" opacity="0.18"/>' for x in (16, 38, 60, 82))
               + '<rect x="104" y="94" width="10" height="30" rx="1" fill="#2E3B44"/>'
               '<rect x="16" y="116" width="40" height="5" rx="2" fill="#F4F1DE"/>'
               '<circle cx="32" cy="144" r="9" fill="#23272E"/><circle cx="32" cy="144" r="4" fill="#8A929C"/><circle cx="94" cy="144" r="9" fill="#23272E"/><circle cx="94" cy="144" r="4" fill="#8A929C"/>'
               '<path d="M14 60 L60 224 M40 30 L112 210" stroke="#FFFFFF" stroke-width="6" opacity="0.13"/>'
               '<rect x="4" y="128" width="118" height="5" fill="#5E6670" opacity="0.0"/>')
        # company sign (top centre)
        top = (f'<rect x="138" y="26" width="164" height="48" rx="8" fill="{o}"/>'
               '<rect x="150" y="38" width="30" height="18" rx="4" fill="#FFFFFF"/><rect x="153" y="41" width="7" height="6" rx="1" fill="#5E9C7E"/><rect x="162" y="41" width="7" height="6" rx="1" fill="#5E9C7E"/><rect x="171" y="41" width="6" height="11" rx="1" fill="#5E9C7E"/>'
               '<circle cx="157" cy="57" r="3.4" fill="#2B2F36"/><circle cx="173" cy="57" r="3.4" fill="#2B2F36"/>'
               '<text x="244" y="49" font-family="Inter" font-weight="800" font-size="11" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">GREENWAY</text>'
               f'<text x="244" y="63" font-family="Inter" font-weight="700" font-size="6" fill="{a}" text-anchor="middle" letter-spacing="2.2">BUSES · PEOPLE TEAM</text>')
        # hiring tracker: one row per column of the process (right)
        bd = ('<rect x="324" y="22" width="112" height="216" rx="4" fill="#7D8790"/><rect x="328" y="26" width="104" height="208" rx="2" fill="#FBFAF6"/>'
              '<text x="380" y="37" font-family="Inter" font-weight="800" font-size="5.4" fill="#2B2F36" text-anchor="middle" letter-spacing="0.8">REQ 14 · WORKSHOP</text>'
              '<text x="380" y="44" font-family="Inter" font-weight="700" font-size="4.4" fill="#6A7280" text-anchor="middle" letter-spacing="0.8">SUPERVISOR</text>')
        rows = ("INTAKE", "AD", "SOURCE", "REACH OUT", "SCREEN", "PANEL", "CLOSE")
        counts = (1, 1, 4, 3, 3, 2, 0)
        notes = ("#FFE58A", "#A8DADC", "#F7B2A6", "#C6E3A8")
        for k, name in enumerate(rows):
            y = 50 + k * 26
            bd += f'<path d="M330 {y} L430 {y}" stroke="#D5D9DE" stroke-width="1"/>'
            bd += f'<text x="332" y="{y+14}" font-family="Inter" font-weight="800" font-size="4.6" fill="#4A5260">{name}</text>'
            for j in range(counts[k]):
                x = 362 + j * 17
                hl = (k == 5 and j == 0)
                bd += f'<rect x="{x}" y="{y+4}" width="14" height="17" fill="{"#FFD23F" if hl else notes[(k+j) % 4]}" stroke="{a if hl else "none"}" stroke-width="1.2" transform="rotate({(-3, 3, -2, 2)[j]} {x+7} {y+12})"/>'
                bd += f'<rect x="{x+3}" y="{y+9}" width="8" height="1.6" fill="#000000" opacity="0.2"/><rect x="{x+3}" y="{y+13}" width="6" height="1.6" fill="#000000" opacity="0.2"/>'
            if k == 6:
                bd += f'<rect x="363" y="{y+5}" width="14" height="16" fill="none" stroke="#B6BFC9" stroke-width="1" stroke-dasharray="2 2"/>'
        # desk
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#C2C8CC"/><rect x="0" y="284" width="{PW}" height="10" fill="#DDE2E5"/><rect x="0" y="294" width="{PW}" height="4" fill="#A3AAB0"/>')
        # laptop with a shared panel slot (left)
        lap = ('<rect x="8" y="216" width="100" height="64" rx="4" fill="#2B2F36"/><rect x="12" y="220" width="92" height="56" rx="2" fill="#F4F6F8"/>'
               '<path d="M0 280 L116 280 L110 288 L6 288 Z" fill="#4A4F5A"/>'
               f'<rect x="12" y="220" width="92" height="9" fill="{o}"/><text x="16" y="227" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF">PANEL · THURSDAY</text>')
        for r in range(3):
            for k in range(4):
                x = 16 + k * 21; y = 234 + r * 13
                free = (r, k) in ((1, 2),)
                lap += f'<rect x="{x}" y="{y}" width="18" height="10" rx="1.5" fill="{"#3C9A6A" if free else "#E3E7EB"}"/>'
        lap += '<text x="49" y="241.5" font-family="Inter" font-weight="700" font-size="3.4" fill="#8A939C" text-anchor="middle"> </text>'
        lap += '<path d="M62 251 l2 2 l4 -4" stroke="#FFFFFF" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
        # headset and a green mug (right)
        hs = ('<path d="M352 268 C352 240 392 240 392 268" stroke="#2B2F36" stroke-width="5" fill="none" stroke-linecap="round"/>'
              '<rect x="344" y="262" width="14" height="20" rx="6" fill="#2B2F36"/><rect x="386" y="262" width="14" height="20" rx="6" fill="#2B2F36"/>'
              '<path d="M352 280 Q362 292 376 286" stroke="#2B2F36" stroke-width="2.5" fill="none"/><circle cx="378" cy="285" r="3.5" fill="#4A5060"/>'
              f'<rect x="408" y="252" width="22" height="30" rx="3" fill="{o}"/><path d="M430 258 Q440 264 430 274" stroke="{o}" stroke-width="3.5" fill="none"/>'
              f'<path d="M419 274 C414 268 416 262 424 259 C424 266 422 270 419 274 Z" fill="#FFFFFF"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{top}{bd}{desk}{lap}{hs}'''
    if c["room"] == "balcony_studio":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.25"/>'
        # string of warm bulbs across the top
        lights = '<path d="M0 10 Q110 30 220 12 Q330 30 440 10" stroke="#5A4A3A" stroke-width="1.5" fill="none"/>'
        import math
        for i in range(1, 20):
            x = i * 22; t = (x % 220) / 220; y = 10 + 20 * 4 * t * (1 - t) * 0.9 + (2 if x < 220 else 2)
            lights += f'<circle cx="{x}" cy="{y+5:.1f}" r="4.2" fill="#FFD98A"/><circle cx="{x}" cy="{y+5:.1f}" r="8" fill="#FFD98A" opacity="0.25"/>'
        # ring light on a stand (left)
        ring = ('<rect x="58" y="160" width="6" height="128" fill="#3A3D44"/><path d="M40 288 L61 270 L82 288" stroke="#3A3D44" stroke-width="5" fill="none"/>'
                '<circle cx="61" cy="104" r="62" fill="#FFF6DA" opacity="0.35"/>'
                '<circle cx="61" cy="104" r="46" fill="none" stroke="#2B2F36" stroke-width="16"/><circle cx="61" cy="104" r="46" fill="none" stroke="#FFFBEE" stroke-width="10"/>'
                '<rect x="52" y="96" width="18" height="34" rx="4" fill="#2B2F36"/><rect x="55" y="100" width="12" height="24" rx="2" fill="#4A5060"/><circle cx="61" cy="104" r="3" fill="#7A8090"/>'
                '<rect x="57" y="130" width="8" height="32" fill="#3A3D44"/>')
        # channel sign with a leaf (top centre)
        top = (f'<rect x="136" y="30" width="168" height="46" rx="23" fill="{o}"/>'
               f'<path d="M160 64 C156 50 162 40 176 36 C178 50 172 60 160 64 Z" fill="{c["cream"]}"/><path d="M160 64 C164 54 168 46 174 40" stroke="{sh}" stroke-width="1.4" fill="none"/>'
               '<text x="236" y="51" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">TINY BALCONY</text>'
               f'<text x="236" y="65" font-family="Inter" font-weight="800" font-size="7" fill="{a}" text-anchor="middle" letter-spacing="2.4">GARDEN</text>')
        # production board with columns and sticky notes (right)
        bd = ('<rect x="328" y="30" width="106" height="170" rx="4" fill="#B98A5C"/><rect x="332" y="34" width="98" height="162" rx="2" fill="#FBFAF6"/>'
              '<text x="381" y="45" font-family="Inter" font-weight="800" font-size="5.6" fill="#3A4250" text-anchor="middle" letter-spacing="1">PRODUCTION BOARD</text>')
        cols = ("IDEAS", "SCRIPT", "EDIT", "UPLOAD")
        notes = ("#FFE58A", "#A8DADC", "#F7B2A6", "#C6E3A8")
        for k, name in enumerate(cols):
            x = 335 + k * 24
            bd += f'<text x="{x+11}" y="56" font-family="Inter" font-weight="800" font-size="3.8" fill="#6A7280" text-anchor="middle">{name}</text>'
            if k: bd += f'<path d="M{x-1} 50 L{x-1} 192" stroke="#D5D9DE" stroke-width="1"/>'
            for j in range((3, 2, 1, 2)[k]):
                bd += f'<rect x="{x+2}" y="{62 + j*22}" width="18" height="17" fill="{notes[(k+j) % 4]}" transform="rotate({(-4, 3, -2)[j % 3]} {x+11} {70 + j*22})"/>'
                bd += f'<rect x="{x+5}" y="{67 + j*22}" width="11" height="1.8" fill="#000000" opacity="0.2"/><rect x="{x+5}" y="{71 + j*22}" width="8" height="1.8" fill="#000000" opacity="0.2"/>'
        # the one highlighted note being moved along the board
        bd += (f'<rect x="383" y="104" width="22" height="20" fill="#FFD23F" stroke="{a}" stroke-width="1.2" transform="rotate(5 394 114)"/>'
               '<text x="394" y="113" font-family="Inter" font-weight="800" font-size="3.8" fill="#4A3A10" text-anchor="middle" transform="rotate(5 394 114)">5 HERBS</text>'
               '<text x="394" y="119" font-family="Inter" font-weight="700" font-size="3.2" fill="#4A3A10" text-anchor="middle" transform="rotate(5 394 114)">SHADY</text>'
               '<path d="M372 116 L380 116 M377 113 L380 116 L377 119" stroke="#E0533A" stroke-width="1.4" fill="none" stroke-linecap="round"/>')
        # desk
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#8C6A4A"/><rect x="0" y="284" width="{PW}" height="10" fill="#A9825C"/><rect x="0" y="294" width="{PW}" height="4" fill="#6E5238"/>')
        # herb pots (left); the mint pot is tipped over
        pots = ''
        for x, lab, leaf in ((14, "BASIL", "#4E9A4A"), (50, "THYME", "#6E8F4E")):
            pots += (f'<path d="M{x} 254 L{x+30} 254 L{x+26} 284 L{x+4} 284 Z" fill="#C9734A"/><rect x="{x-2}" y="250" width="34" height="7" rx="2" fill="#B5643E"/>'
                     f'<rect x="{x+4}" y="262" width="22" height="9" rx="1" fill="#FBF6EA"/><text x="{x+15}" y="268.6" font-family="Inter" font-weight="800" font-size="4.2" fill="#5A3A2A" text-anchor="middle">{lab}</text>')
            pots += ''.join(f'<ellipse cx="{x+15+dx}" cy="{244+dy}" rx="7" ry="4.5" fill="{leaf}" transform="rotate({r} {x+15+dx} {244+dy})"/>' for dx, dy, r in ((-8, 2, -30), (8, 2, 30), (0, -6, 90), (-5, -12, -60), (6, -14, 60)))
        pots += ('<g transform="rotate(-78 104 282)"><path d="M90 254 L120 254 L116 284 L94 284 Z" fill="#C9734A"/><rect x="88" y="250" width="34" height="7" rx="2" fill="#B5643E"/></g>'
                 '<path d="M78 282 Q72 278 66 283 Q72 285 78 284 Z" fill="#4A3426"/><ellipse cx="70" cy="279" rx="6" ry="3.5" fill="#3E9A6A" transform="rotate(-20 70 279)"/>'
                 '<ellipse cx="76" cy="275" rx="5" ry="3" fill="#3E9A6A" transform="rotate(30 76 275)"/>')
        # laptop with an upload checklist (right) and a mug
        lap = ('<rect x="338" y="214" width="92" height="64" rx="4" fill="#2B2F36"/><rect x="342" y="218" width="84" height="56" rx="2" fill="#F4F6F8"/>'
               '<path d="M330 278 L438 278 L432 286 L336 286 Z" fill="#4A4F5A"/>'
               f'<rect x="346" y="222" width="34" height="20" rx="1.5" fill="{o}"/><circle cx="356" cy="234" r="5" fill="#FFD23F"/><ellipse cx="370" cy="236" rx="7" ry="4" fill="#3E9A6A"/>'
               '<text x="384" y="228" font-family="Inter" font-weight="800" font-size="3.8" fill="#2B2F36">UPLOAD</text>'
               '<rect x="384" y="232" width="38" height="2.4" rx="1.2" fill="#C3CAD2"/><rect x="384" y="237" width="30" height="2.4" rx="1.2" fill="#C3CAD2"/>')
        for i, t in enumerate(("CAPTIONS CHECKED", "AI USE: DISCLOSED", "PAID PROMO: YES")):
            y = 249 + i * 8
            lap += (f'<rect x="346" y="{y-4.5}" width="5.5" height="5.5" rx="1" fill="#3C8D5A"/><path d="M347.2 {y-1.8} l1.5 1.6 l2.4 -3" stroke="#FFFFFF" stroke-width="1" fill="none"/>'
                    f'<text x="355" y="{y}" font-family="Inter" font-weight="700" font-size="4" fill="#3A4250">{t}</text>')
        lap += f'<rect x="300" y="256" width="22" height="28" rx="3" fill="{a}"/><path d="M322 262 Q332 266 322 276" stroke="{a}" stroke-width="3.5" fill="none"/>'
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{lights}{ring}{top}{bd}{desk}{pots}{lap}'''
    if c["room"] == "van_workshop":
        a = c["accent"]; o = c["outfit"]
        # plywood van lining with panel seams and rivets
        ply = ''.join(f'<path d="M{x} 0 L{x} 290" stroke="#A88C66" stroke-width="2" opacity="0.6"/>' for x in (110, 330))
        ply += ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#8C7454"/>' for x in (116, 324) for y in range(80, 280, 40))
        # copper pipe lengths on a ceiling rack
        pipes = '<rect x="0" y="0" width="440" height="14" fill="#5E4A36"/>'
        pipes += ''.join(f'<rect x="{x0}" y="{y}" width="{w}" height="4.5" rx="2" fill="#C8763E"/><rect x="{x0}" y="{y}" width="{w}" height="1.5" rx="0.7" fill="#F0B07A" opacity="0.8"/>' for x0, y, w in ((0, 2, 300), (60, 7.5, 380), (0, 13, 240)))
        pipes += ''.join(f'<rect x="{x}" y="0" width="6" height="20" fill="#3A3A40"/>' for x in (70, 220, 370))
        # parts bins on a rack (left)
        rack = '<rect x="6" y="74" width="98" height="150" rx="3" fill="#4A4E57"/>'
        labels = ("COMP", "PTFE", "VALVE", "WASHER", "ELBOW", "TEE", "CLIPS", "FUSES", "O-RING")
        cols = ("#2F7BC0", "#E8742A", "#3C9A5F")
        for r in range(3):
            rack += f'<rect x="6" y="{120 + r*50}" width="98" height="4" fill="#33363D"/>'
            for k in range(3):
                x = 10 + k * 31; y = 84 + r * 50
                rack += f'<path d="M{x} {y} L{x+28} {y} L{x+28} {y+36} L{x} {y+36} Z" fill="{cols[(r+k) % 3]}"/><path d="M{x} {y+14} L{x+28} {y+14}" stroke="#000000" stroke-width="1" opacity="0.15"/>'
                rack += f'<rect x="{x+3}" y="{y+18}" width="22" height="10" rx="1" fill="#FFFFFF"/><text x="{x+14}" y="{y+25.5}" font-family="Inter" font-weight="800" font-size="{4.6 if len(labels[r*3+k]) < 6 else 3.8}" fill="#2B2F36" text-anchor="middle">{labels[r*3+k]}</text>'
        rack += '<text x="55" y="70" font-family="Inter" font-weight="800" font-size="6" fill="#5E4A36" text-anchor="middle" letter-spacing="1">VAN STOCK</text>'
        # company sign with a water drop and a flame (top centre)
        top = (f'<rect x="138" y="24" width="164" height="46" rx="7" fill="{o}"/>'
               '<path d="M158 34 C164 42 168 48 168 54 C168 60 163 64 158 64 C153 64 148 60 148 54 C148 48 152 42 158 34 Z" fill="#7FD3EC"/>'
               f'<path d="M174 64 C168 58 170 50 176 44 C176 50 180 50 180 46 C186 52 186 60 180 64 Z" fill="{a}"/>'
               '<text x="240" y="45" font-family="Inter" font-weight="800" font-size="10.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">BRIGHTWATER</text>'
               f'<text x="240" y="60" font-family="Inter" font-weight="700" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="1.4">PLUMBING &amp; HEATING</text>')
        # pressure gauge on a short pipe (right, top)
        import math
        g = ('<rect x="370" y="20" width="10" height="34" fill="#C8763E"/><rect x="364" y="50" width="22" height="10" rx="2" fill="#B8BEC6"/>'
             '<circle cx="375" cy="96" r="38" fill="#3A3D44"/><circle cx="375" cy="96" r="33" fill="#FBFAF6"/>'
             '<path d="M352 119 A33 33 0 0 1 375 63" stroke="#3C9A5F" stroke-width="5" fill="none" opacity="0.8"/>'
             '<path d="M398 74 A33 33 0 0 1 398 119" stroke="#D2453A" stroke-width="5" fill="none" opacity="0.8"/>')
        g += ''.join(f'<rect x="374" y="66" width="2" height="6" fill="#2B2F36" transform="rotate({ang} 375 96)"/>' for ang in range(-120, 121, 30))
        g += ('<text x="375" y="114" font-family="Inter" font-weight="800" font-size="6" fill="#2B2F36" text-anchor="middle">BAR</text>'
              '<path d="M375 96 L375 70" stroke="#D2453A" stroke-width="2.6" stroke-linecap="round" transform="rotate(-25 375 96)"/><circle cx="375" cy="96" r="3.5" fill="#2B2F36"/>')
        # job card clipboard (right, middle)
        cl = ('<rect x="330" y="146" width="104" height="114" rx="4" fill="#8A6A48"/><rect x="335" y="152" width="94" height="104" rx="2" fill="#FFFFFF"/>'
              '<rect x="364" y="142" width="36" height="12" rx="3" fill="#B8BEC6"/>'
              '<text x="382" y="166" font-family="Inter" font-weight="800" font-size="6.2" fill="#2B2F36" text-anchor="middle" letter-spacing="0.8">TODAY\'S JOBS</text>')
        for i, (t, done) in enumerate((("07:15", 1), ("09:30", 1), ("11:00", 0), ("13:30", 0), ("16:00", 0))):
            y = 178 + i * 15
            cl += f'<text x="340" y="{y+3}" font-family="Inter" font-weight="700" font-size="5.4" fill="#5A6470">{t}</text>'
            cl += f'<rect x="362" y="{y-0.5}" width="{(44, 50, 38, 46, 40)[i]}" height="2.8" rx="1.4" fill="#B6BFC9"/>'
            if done:
                cl += f'<path d="M414 {y} l2.5 3 l5 -6" stroke="#3C8D5A" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            else:
                cl += f'<rect x="414" y="{y-4}" width="7" height="7" rx="1" fill="none" stroke="#8E97A4" stroke-width="1"/>'
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.22"/>'
        # fold-down bench: phone with a voicemail summary and a toolbag (left), pipe wrench and flask (right)
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#6E5A44"/><rect x="0" y="284" width="{PW}" height="10" fill="#8C735A"/><rect x="0" y="294" width="{PW}" height="4" fill="#54442F"/>'
                '<rect x="8" y="234" width="50" height="48" rx="3" fill="#2B2F36"/><rect x="58" y="246" width="56" height="38" rx="4" fill="#E8742A"/><rect x="58" y="246" width="56" height="9" rx="3" fill="#C25E1E"/>'
                '<path d="M70 246 Q86 228 102 246" stroke="#2B2F36" stroke-width="4" fill="none"/>'
                '<rect x="64" y="262" width="44" height="3" rx="1.5" fill="#C25E1E"/>'
                '<rect x="11" y="237" width="44" height="42" rx="2" fill="#F7F9FB"/>'
                f'<rect x="11" y="237" width="44" height="8" fill="{o}"/><text x="33" y="243" font-family="Inter" font-weight="800" font-size="3.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.3">VOICEMAIL</text>'
                '<text x="14" y="251" font-family="Inter" font-weight="700" font-size="3.6" fill="#5A6470">21:40 · SUMMARY</text>'
                + ''.join(f'<rect x="14" y="{y}" width="{w}" height="2.2" rx="1.1" fill="#C3CAD2"/>' for y, w in ((255, 36), (259, 30), (263, 34), (267, 24)))
                + f'<rect x="14" y="271" width="38" height="5.5" rx="1.5" fill="{a}"/><text x="33" y="275.2" font-family="Inter" font-weight="800" font-size="3.4" fill="#FFFFFF" text-anchor="middle">CALL BACK</text>'
                # pipe wrench
                '<rect x="330" y="272" width="62" height="7" rx="3" fill="#C2342C" transform="rotate(-8 361 275)"/>'
                '<path d="M386 262 L402 262 L404 276 L388 278 Z" fill="#6A6F78" transform="rotate(-8 361 275)"/><path d="M386 268 L400 268" stroke="#3A3D44" stroke-width="2" transform="rotate(-8 361 275)"/>'
                # flask
                f'<rect x="408" y="236" width="20" height="48" rx="5" fill="#2F7BC0"/><rect x="410" y="230" width="16" height="9" rx="2" fill="#2B2F36"/><rect x="408" y="252" width="20" height="5" fill="{a}"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{ply}{pipes}{rack}{top}{g}{cl}{desk}'''
    if c["room"] == "tile_office":
        a = c["accent"]; o = c["outfit"]
        # tile sample board: a grid of patterned tiles (left)
        tb = '<rect x="8" y="22" width="106" height="150" rx="4" fill="#6B5845"/><rect x="12" y="26" width="98" height="142" rx="2" fill="#F4EFE6"/>'
        tb += '<text x="61" y="38" font-family="Inter" font-weight="800" font-size="6.4" fill="#3A4A5C" text-anchor="middle" letter-spacing="1.2">NEW SAMPLES</text>'
        pats = [("#1F6B8C", "#F4EFE6"), ("#E0A43A", "#FFFFFF"), ("#C4473A", "#F4EFE6"), ("#3E8C6E", "#F4EFE6"), ("#2B3A5C", "#E0A43A"), ("#D9CFC0", "#1F6B8C")]
        for r in range(4):
            for k in range(3):
                x = 17 + k * 30; y = 44 + r * 30; f, g = pats[(r * 3 + k) % 6]
                tb += f'<rect x="{x}" y="{y}" width="27" height="27" fill="{f}"/>'
                if (r + k) % 3 == 0:
                    tb += f'<circle cx="{x+13.5}" cy="{y+13.5}" r="8" fill="none" stroke="{g}" stroke-width="2.2"/><circle cx="{x+13.5}" cy="{y+13.5}" r="2.5" fill="{g}"/>'
                elif (r + k) % 3 == 1:
                    tb += f'<path d="M{x} {y+13.5} L{x+13.5} {y} L{x+27} {y+13.5} L{x+13.5} {y+27} Z" fill="none" stroke="{g}" stroke-width="2"/>'
                else:
                    tb += f'<path d="M{x} {y} L{x+27} {y+27} M{x+27} {y} L{x} {y+27}" stroke="{g}" stroke-width="1.6"/>'
        # plant on a stand under the board (left)
        plant = ('<path d="M44 236 L80 236 L76 278 L48 278 Z" fill="#C9845A"/><rect x="42" y="232" width="40" height="7" rx="2" fill="#B5734B"/>'
                 '<path d="M62 232 C50 210 34 204 24 208 C36 214 48 222 60 234 Z M62 232 C66 206 80 194 92 194 C84 204 74 218 64 234 Z M62 232 C60 208 62 192 68 182 C70 198 68 214 64 234 Z" fill="#4E8C5A"/>'
                 '<path d="M62 232 C48 196 40 190 30 190 C40 200 50 214 60 232 Z" fill="#6AA56E"/>')
        # company sign with a kingfisher (top centre)
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="#1F3A5C"/>'
               '<path d="M162 38 C164 30 172 26 180 28 L194 24 L184 32 C186 40 180 46 172 46 C166 46 162 42 162 38 Z" fill="#2E9CCB"/>'
               '<path d="M166 42 C170 46 178 46 182 42 C180 48 170 50 166 42 Z" fill="#E8833A"/><circle cx="176" cy="33" r="1.6" fill="#FFFFFF"/>'
               '<text x="242" y="34" font-family="Inter" font-weight="800" font-size="9.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.9">KINGFISHER</text>'
               f'<text x="242" y="48" font-family="Inter" font-weight="600" font-size="6.4" fill="{a}" text-anchor="middle" letter-spacing="2.8">TILES</text>')
        # wall clock (right, top)
        import math
        clk = '<circle cx="380" cy="62" r="44" fill="#2B2F36"/><circle cx="380" cy="62" r="39" fill="#FBFAF7"/>'
        clk += ''.join(f'<rect x="379" y="{26 if i % 3 == 0 else 27}" width="{2.4 if i % 3 == 0 else 1.4}" height="{7 if i % 3 == 0 else 4}" fill="#2B2F36" transform="rotate({i*30} 380 62)"/>' for i in range(12))
        clk += ('<path d="M380 62 L366 54" stroke="#2B2F36" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M380 62 L380 32" stroke="#2B2F36" stroke-width="2.6" stroke-linecap="round" transform="rotate(240 380 62)"/>'
                f'<circle cx="380" cy="62" r="3.5" fill="{a}"/>')
        # TODAY'S EMAILS checklist (right, middle)
        cl = ('<rect x="318" y="120" width="118" height="112" rx="4" fill="#FFFFFF" stroke="#B5BEC8" stroke-width="1.5"/>'
              f'<rect x="318" y="120" width="118" height="16" rx="4" fill="{o}"/><rect x="318" y="130" width="118" height="6" fill="{o}"/>'
              '<text x="377" y="131.5" font-family="Inter" font-weight="800" font-size="6.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">TODAY\'S 7 EMAILS</text>')
        for i, (t, done) in enumerate((("08:40", 1), ("09:30", 1), ("11:00", 1), ("13:15", 0), ("14:30", 0), ("15:45", 0), ("17:50", 0))):
            y = 146 + i * 12
            cl += f'<text x="324" y="{y+3}" font-family="Inter" font-weight="700" font-size="5.4" fill="#5A6470">{t}</text>'
            cl += f'<rect x="346" y="{y-0.5}" width="{(56, 48, 60, 44, 52, 40, 58)[i]}" height="2.6" rx="1.3" fill="#B6BFC9"/>'
            if done:
                cl += f'<path d="M418 {y} l2.5 3 l5 -6" stroke="#3C8D5A" stroke-width="1.7" fill="none" stroke-linecap="round"/>'
            else:
                cl += f'<rect x="418" y="{y-4}" width="7" height="7" rx="1" fill="none" stroke="#8E97A4" stroke-width="1"/>'
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.25"/>'
        # desk: laptop with an email draft (left), tile samples and a mug (right)
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#8A7A6A"/><rect x="0" y="284" width="{PW}" height="10" fill="#A59482"/><rect x="0" y="294" width="{PW}" height="4" fill="#6E6052"/>'
                '<rect x="10" y="222" width="100" height="58" rx="4" fill="#2B2F36"/><rect x="14" y="226" width="92" height="50" rx="2" fill="#FBFCFD"/>'
                f'<rect x="14" y="226" width="92" height="8" fill="{o}"/><text x="18" y="232" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" letter-spacing="0.5">NEW MESSAGE</text>'
                '<text x="18" y="241" font-family="Inter" font-weight="700" font-size="4.2" fill="#5A6470">To:</text><rect x="28" y="238" width="44" height="2.6" rx="1.3" fill="#B6BFC9"/>'
                '<text x="18" y="248" font-family="Inter" font-weight="700" font-size="4.2" fill="#5A6470">Subject:</text><rect x="38" y="245" width="38" height="2.6" rx="1.3" fill="#B6BFC9"/>'
                + ''.join(f'<rect x="18" y="{y}" width="{w}" height="2.4" rx="1.2" fill="#CDD3DA"/>' for y, w in ((253, 80), (258, 70), (263, 76)))
                + f'<rect x="60" y="267" width="42" height="7" rx="2" fill="#3C8D5A"/><text x="81" y="272.3" font-family="Inter" font-weight="800" font-size="4.2" fill="#FFFFFF" text-anchor="middle">CHECK, THEN SEND</text>'
                '<rect x="4" y="279" width="112" height="6" rx="2" fill="#9EA3AA"/>'
                # stacked tile samples
                '<rect x="362" y="270" width="44" height="7" fill="#1F6B8C"/><rect x="366" y="263" width="40" height="7" fill="#E0A43A"/><rect x="358" y="277" width="48" height="7" fill="#F4EFE6" stroke="#C9C0B2" stroke-width="1"/>'
                '<path d="M366 263 L406 263" stroke="#FFFFFF" stroke-width="1" opacity="0.5"/>'
                # mug with a kingfisher-blue band
                '<rect x="410" y="258" width="20" height="26" rx="3" fill="#FFFFFF" stroke="#D3D9E0" stroke-width="1"/><rect x="410" y="266" width="20" height="6" fill="#2E9CCB"/>'
                '<path d="M430 264 Q437 271 430 278" stroke="#D3D9E0" stroke-width="2.5" fill="none"/>'
                '<path d="M416 253 q3 -6 0 -12 M423 253 q3 -6 0 -12" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.7"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{tb}{plant}{top}{clk}{cl}{desk}'''
    if c["room"] == "new_starter_desk":
        a = c["accent"]; o = c["outfit"]
        # window onto trees and a bright sky (left)
        win = ('<rect x="8" y="24" width="104" height="150" rx="4" fill="#F7F8F4"/>'
               '<defs><linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CCBEB"/><stop offset="1" stop-color="#DCEFF7"/></linearGradient></defs>'
               '<rect x="14" y="30" width="92" height="138" fill="url(#nsky)"/>'
               '<ellipse cx="40" cy="58" rx="16" ry="6" fill="#FFFFFF" opacity="0.85"/><ellipse cx="78" cy="46" rx="12" ry="4.5" fill="#FFFFFF" opacity="0.75"/>'
               '<rect x="14" y="120" width="92" height="48" fill="#B9C9B0"/><rect x="58" y="96" width="30" height="40" fill="#D9D2C2"/>'
               + ''.join(f'<rect x="{x}" y="{y}" width="5" height="5" fill="#8FA9C4"/>' for x in (62, 72, 81) for y in (102, 114))
               + '<circle cx="34" cy="116" r="16" fill="#6E9F5A"/><circle cx="24" cy="128" r="12" fill="#5E8F4C"/><circle cx="46" cy="128" r="12" fill="#7BAE64"/><rect x="32" y="134" width="5" height="20" fill="#7A5638"/>'
               '<circle cx="96" cy="132" r="11" fill="#5E8F4C"/><rect x="94" y="140" width="4" height="16" fill="#7A5638"/>'
               '<rect x="58" y="30" width="4" height="138" fill="#F7F8F4"/><rect x="14" y="96" width="92" height="4" fill="#F7F8F4"/>'
               '<rect x="4" y="172" width="112" height="7" rx="2" fill="#E2E6DE"/>')
        # balloons tied for the first day (left, below the window)
        bal = (''.join(f'<path d="M{x} {y+16} Q{x+(84-x)*0.3:.0f} {y+50} 84 272" stroke="#7A8088" stroke-width="1" fill="none"/>' for x, y in ((62, 196), (84, 188), (100, 204)))
               + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="15" fill="{col}"/><ellipse cx="{x-4}" cy="{y-5}" rx="3" ry="5" fill="#FFFFFF" opacity="0.45"/><path d="M{x-2} {y+15} L{x+2} {y+15} L{x} {y+18} Z" fill="{col}"/>'
                         for x, y, col in ((62, 196, a), (84, 188, "#4FA3A5"), (100, 204, "#F2C14E"))))
        # company sign with a leaf (top centre)
        top = ('<rect x="150" y="14" width="140" height="44" rx="6" fill="#24433A"/>'
               '<path d="M170 46 C160 34 166 22 182 20 C184 34 180 42 170 46 Z" fill="#8CC56E"/><path d="M170 46 L178 28" stroke="#24433A" stroke-width="1.4"/>'
               '<circle cx="186" cy="40" r="5" fill="#E2573A"/><path d="M186 35 L187 32" stroke="#6B4A2A" stroke-width="1.2"/>'
               '<text x="238" y="34" font-family="Inter" font-weight="800" font-size="9.4" fill="#F4F1E6" text-anchor="middle" letter-spacing="0.8">ORCHARDLINE</text>'
               '<text x="238" y="48" font-family="Inter" font-weight="600" font-size="6.4" fill="#BFE0A8" text-anchor="middle" letter-spacing="2.6">SUPPLIES</text>')
        # whiteboard: my first 90 days, three columns (right, top)
        wb = ('<rect x="318" y="12" width="118" height="110" rx="4" fill="#B9C0C8"/><rect x="321" y="15" width="112" height="104" rx="2" fill="#FFFFFF"/>'
              '<text x="377" y="27" font-family="Inter" font-weight="800" font-size="6.6" fill="#2B3546" text-anchor="middle" letter-spacing="1">MY FIRST 90 DAYS</text>')
        for i, (lab, col, done) in enumerate((("30", "#3C8D5A", 3), ("60", "#2D6FB8", 1), ("90", a, 0))):
            x = 326 + i * 36
            wb += f'<rect x="{x}" y="33" width="32" height="12" rx="2" fill="{col}"/><text x="{x+16}" y="42" font-family="Inter" font-weight="800" font-size="7.4" fill="#FFFFFF" text-anchor="middle">{lab}</text>'
            for k in range(4):
                y = 54 + k * 15
                if k < done:
                    wb += f'<path d="M{x+1} {y} l2.5 3 l4.5 -6" stroke="#3C8D5A" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
                else:
                    wb += f'<rect x="{x}" y="{y-4}" width="7" height="7" rx="1" fill="none" stroke="#8E97A4" stroke-width="1"/>'
                wb += f'<rect x="{x+10}" y="{y-1.5}" width="{(20, 16, 21, 14)[(i+k) % 4]}" height="2.4" rx="1.2" fill="#A7AFBA"/>'
        wb += '<rect x="400" y="120" width="24" height="4" rx="1.5" fill="#8E97A4"/><rect x="404" y="119" width="7" height="3" rx="1" fill="#E2573A"/>'
        # who's who: a small org chart of sticky notes (right, middle)
        org = ('<rect x="318" y="136" width="118" height="92" rx="4" fill="#9C7A54"/><rect x="321" y="139" width="112" height="86" rx="2" fill="#D3B488"/>'
               '<text x="377" y="150" font-family="Inter" font-weight="800" font-size="6.4" fill="#5A3F22" text-anchor="middle" letter-spacing="1.2">WHO DOES WHAT</text>'
               '<path d="M377 166 L377 176 M341 176 L413 176 M341 176 L341 186 M377 176 L377 186 M413 176 L413 186 M377 202 L377 208" stroke="#5A3F22" stroke-width="1.2" fill="none"/>')
        for x, y, col, lab in ((365, 154, "#F6E7A8", "PRIYA"), (329, 186, "#CFE6F2", "SALES"), (365, 186, "#F7D9CF", "OPS"), (401, 186, "#D8EFC8", "STOCK"), (365, 208, a, "ME")):
            org += (f'<rect x="{x}" y="{y}" width="24" height="{12 if lab != "ME" else 13}" rx="1.5" fill="{col}"/>'
                    f'<text x="{x+12}" y="{y+8.4}" font-family="Inter" font-weight="800" font-size="{5 if lab != "ME" else 6.4}" fill="{"#FFFFFF" if lab == "ME" else "#3A3A48"}" text-anchor="middle">{lab}</text>')
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.22"/>'
        # desk: laptop with a glossary (left), welcome box, notebook and mug (right)
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#C9AE8A"/><rect x="0" y="284" width="{PW}" height="10" fill="#DCC4A2"/><rect x="0" y="294" width="{PW}" height="4" fill="#A88E6A"/>'
                '<rect x="14" y="234" width="88" height="46" rx="4" fill="#2B2F36"/><rect x="18" y="238" width="80" height="38" rx="2" fill="#FBFCFD"/>'
                '<text x="23" y="247" font-family="Inter" font-weight="800" font-size="5.8" fill="#24433A" letter-spacing="0.5">MY GLOSSARY</text>'
                + ''.join(f'<text x="23" y="{y}" font-family="Inter" font-weight="800" font-size="4.6" fill="{a}">{t}</text><rect x="40" y="{y-3}" width="{w}" height="2.2" rx="1.1" fill="#A8AEB8"/>'
                          for t, y, w in (("SKU", 255, 42), ("ETA", 262, 34), ("3PL", 269, 40)))
                + '<rect x="82" y="241" width="12" height="6" rx="1.5" fill="#3C8D5A"/><path d="M85 244 l1.8 1.8 l3.4 -3.4" stroke="#FFFFFF" stroke-width="1" fill="none"/>'
                '<rect x="8" y="279" width="100" height="6" rx="2" fill="#9EA3AA"/>'
                # welcome box
                f'<path d="M330 252 L392 252 L396 284 L326 284 Z" fill="#E9DCC4"/><path d="M326 252 L340 242 L382 242 L396 252 Z" fill="#F3EAD8"/>'
                f'<rect x="333" y="258" width="56" height="12" rx="2" fill="{o}"/><text x="361" y="266.4" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">WELCOME!</text>'
                '<path d="M350 242 C348 232 356 226 362 232 C368 226 376 232 374 242" stroke="#E2573A" stroke-width="2.4" fill="none"/>'
                '<rect x="346" y="272" width="30" height="9" rx="1" fill="#24433A"/><path d="M352 276.5 L370 276.5" stroke="#BFE0A8" stroke-width="1.2"/>'
                # mug with a leaf
                '<rect x="402" y="260" width="20" height="24" rx="3" fill="#FFFFFF" stroke="#D3D9E0" stroke-width="1"/><path d="M422 266 Q430 272 422 278" stroke="#D3D9E0" stroke-width="2.5" fill="none"/>'
                '<path d="M408 276 C404 270 407 265 414 264 C415 270 413 274 408 276 Z" fill="#8CC56E"/>'
                '<path d="M408 255 q3 -6 0 -12 M416 255 q3 -6 0 -12" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.7"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{bal}{top}{wb}{org}{desk}'''
    if c["room"] == "community_hall":
        a = c["accent"]; nv = c["outfit"]
        # bunting across the top
        bunt = '<path d="M0 8 Q110 30 220 10 Q330 30 440 8" stroke="#8A6A44" stroke-width="1.5" fill="none"/>'
        cols = ["#E9A43A", "#5E9F8A", "#D9624A", "#5B7DB8", "#F2D16B"]
        for i, x in enumerate(range(6, 440, 22)):
            if 140 < x < 300: continue
            y = 8 + 20 * (1 - ((x % 220) / 110 - 1) ** 2) if x < 220 else 10 + 20 * (1 - (((x - 220) % 220) / 110 - 1) ** 2)
            bunt += f'<path d="M{x} {y:.0f} L{x+14} {y+1:.0f} L{x+7} {y+16:.0f} Z" fill="{cols[i % 5]}"/>'
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="{nv}"/>'
               f'<path d="M168 30 C162 22 152 28 158 36 L168 46 L178 36 C184 28 174 22 168 30 Z" fill="{a}"/>'
               '<text x="238" y="33" font-family="Inter" font-weight="800" font-size="8.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">TOLLGATE LANE</text>'
               f'<text x="238" y="48" font-family="Inter" font-weight="600" font-size="6.2" fill="{a}" text-anchor="middle" letter-spacing="2">FRIENDS</text>')
        # serving hatch with a tea urn and cups (left)
        hatch = ('<rect x="8" y="40" width="112" height="132" rx="4" fill="#E9DFC9" stroke="#B9A27E" stroke-width="3"/>'
                 '<rect x="16" y="48" width="96" height="88" fill="#6D5A44"/>'
                 '<path d="M16 48 L112 48 L112 62 L16 62 Z" fill="#5A4A38"/>'
                 '<rect x="10" y="136" width="108" height="10" rx="2" fill="#C9B28A"/>'
                 # urn
                 '<rect x="34" y="84" width="34" height="52" rx="6" fill="#C9CED6"/><rect x="34" y="92" width="34" height="5" fill="#A9AFB8"/>'
                 '<ellipse cx="51" cy="84" rx="17" ry="4" fill="#DDE1E7"/><rect x="47" y="76" width="8" height="6" rx="2" fill="#3A3F48"/>'
                 '<rect x="66" y="118" width="10" height="4" rx="1" fill="#3A3F48"/><path d="M76 120 L76 128" stroke="#3A3F48" stroke-width="2"/>'
                 '<path d="M40 104 L62 104" stroke="#FFFFFF" stroke-width="2" opacity="0.5"/>'
                 # cups and saucers on the counter
                 + ''.join(f'<ellipse cx="{x}" cy="134" rx="9" ry="2.5" fill="#FFFFFF"/><path d="M{x-6} 124 L{x+6} 124 L{x+5} 133 L{x-5} 133 Z" fill="{col}"/><path d="M{x+6} 126 q4 2 0 5" stroke="{col}" stroke-width="1.6" fill="none"/>' for x, col in ((88, "#5E9F8A"), (104, "#D9624A"), (22, "#5B7DB8")))
                 + f'<rect x="30" y="152" width="68" height="16" rx="3" fill="{a}"/><text x="64" y="163" font-family="Inter" font-weight="800" font-size="7" fill="{nv}" text-anchor="middle" letter-spacing="1">LUNCH CLUB</text>')
        # stacked chairs (left, low)
        chairs = ''.join(f'<path d="M{14+k*3} {196+k*7} L{54+k*3} {196+k*7} L{54+k*3} {204+k*7}" stroke="#4E7D6E" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(5))
        chairs += '<path d="M18 232 L16 284 M52 232 L56 284 M18 196 L14 170 M52 196 L50 172" stroke="#3A3F48" stroke-width="3" stroke-linecap="round"/><rect x="12" y="166" width="42" height="10" rx="3" fill="#4E7D6E"/>'
        # PHONE FRIENDS rota (right, top)
        rota = ('<rect x="310" y="30" width="124" height="98" rx="4" fill="#FFFFFF" stroke="#B9A27E" stroke-width="1.5"/>'
                f'<text x="320" y="45" font-family="Inter" font-weight="800" font-size="6.6" fill="{nv}" letter-spacing="1">PHONE FRIENDS ROTA</text>'
                f'<path d="M320 49 L396 49" stroke="{a}" stroke-width="2"/>')
        for i, d in enumerate("MTWTF"):
            x = 320 + i * 22
            rota += f'<text x="{x+8}" y="60" font-family="Inter" font-weight="700" font-size="6" fill="#5A6470" text-anchor="middle">{d}</text>'
            for r in range(4):
                filled = (i * 3 + r) % 5 != 0
                rota += f'<circle cx="{x+8}" cy="{70+r*14}" r="4.5" fill="{["#5E9F8A", "#E9A43A", "#5B7DB8", "#D9624A"][(i + r) % 4] if filled else "none"}" stroke="#C3C8CF" stroke-width="{0 if filled else 1.2}"/>'
        # thank-you cards and a photo pinned on a cork strip (right, middle)
        cork = ('<rect x="316" y="142" width="114" height="74" rx="3" fill="#C99E68"/>'
                '<rect x="324" y="150" width="40" height="30" rx="1" fill="#FFFFFF" transform="rotate(-6 344 165)"/>'
                f'<text x="344" y="168" font-family="Inter" font-weight="800" font-size="6" fill="#D9624A" text-anchor="middle" transform="rotate(-6 344 165)">THANK YOU</text>'
                '<rect x="372" y="148" width="50" height="36" rx="1" fill="#F6F0E4" transform="rotate(4 397 166)"/>'
                '<rect x="376" y="152" width="42" height="24" fill="#9CC3B4" transform="rotate(4 397 166)"/>'
                '<circle cx="388" cy="164" r="5" fill="#E9C9A0" transform="rotate(4 397 166)"/><circle cx="404" cy="165" r="5" fill="#B07A52" transform="rotate(4 397 166)"/>'
                '<rect x="332" y="188" width="52" height="22" rx="1" fill="#FCE8A8" transform="rotate(3 358 199)"/>'
                f'<text x="358" y="201" font-family="Inter" font-weight="700" font-size="5.2" fill="{nv}" text-anchor="middle" transform="rotate(3 358 199)">VOLUNTEERS</text>'
                f'<text x="358" y="207" font-family="Inter" font-weight="700" font-size="5.2" fill="{nv}" text-anchor="middle" transform="rotate(3 358 199)">WELCOME</text>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{col}"/>' for x, y, col in ((344, 150, "#D9624A"), (397, 148, "#5B7DB8"), (358, 188, "#5E9F8A"))))
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#A07E58"/><rect x="0" y="284" width="{PW}" height="10" fill="#BF9C72"/><rect x="0" y="294" width="{PW}" height="4" fill="#80603F"/>'
                # landline phone (left)
                '<rect x="62" y="262" width="48" height="22" rx="5" fill="#D9624A"/><rect x="58" y="252" width="56" height="12" rx="6" fill="#B84E38"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#F6F0E4"/>' for x in (76, 86, 96) for y in (270, 277))
                + '<path d="M62 270 C44 272 46 288 38 292" stroke="#B84E38" stroke-width="2" fill="none"/>'
                # laptop with the funder report (right)
                '<rect x="336" y="226" width="94" height="56" rx="4" fill="#2A2E36"/><rect x="340" y="230" width="86" height="48" rx="2" fill="#F6F8FA"/>'
                f'<text x="346" y="240" font-family="Inter" font-weight="800" font-size="5.5" fill="{nv}" letter-spacing="0.6">FUNDER REPORT</text>'
                + ''.join(f'<rect x="346" y="{y}" width="{w}" height="3" rx="1.5" fill="#B6BFC9"/>' for y, w in ((246, 70), (252, 58), (258, 66), (264, 44)))
                + f'<rect x="388" y="268" width="32" height="7" rx="2" fill="#5E9F8A"/><text x="404" y="273.4" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle">VERIFY</text>'
                '<rect x="330" y="282" width="106" height="5" rx="2" fill="#3A3F48"/>'
                # cake tin and a mug
                f'<rect x="282" y="266" width="36" height="18" rx="4" fill="#5E9F8A"/><ellipse cx="300" cy="266" rx="18" ry="4" fill="#78B5A1"/><circle cx="300" cy="275" r="4" fill="{a}"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="210" r="160" fill="#FFFFFF" opacity="0.2"/>
        {bunt}{top}{hatch}{chairs}{rota}{cork}{desk}'''
    if c["room"] == "writing_loft":
        a = c["accent"]; o = c["outfit"]; s = c["shirt"]
        plank = "#9C7450"; beam = "#6E4C30"
        # sloped attic ceiling (top-left) with an angled skylight onto a dusky, rainy sky
        slope = (f'<path d="M0 0 L176 0 L0 220 Z" fill="{plank}"/>'
                 + ''.join(f'<path d="M{x} 0 L0 {x*220/176:.0f}" stroke="#7E5A3C" stroke-width="1.6" opacity="0.55"/>' for x in (34, 68, 102, 136))
                 + '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3F6B"/><stop offset="0.6" stop-color="#7C6A8E"/><stop offset="1" stop-color="#D9A08A"/></linearGradient>'
                 '<clipPath id="sky"><rect x="0" y="48" width="110" height="44" transform="rotate(-51.3 55 70)"/></clipPath></defs>'
                 '<g clip-path="url(#sky)"><rect x="0" y="0" width="140" height="140" fill="url(#dusk)"/>'
                 '<ellipse cx="60" cy="40" rx="34" ry="10" fill="#9A93AE" opacity="0.55"/><ellipse cx="34" cy="74" rx="30" ry="8" fill="#B7A2B0" opacity="0.5"/>'
                 '<path d="M0 128 L18 112 L30 120 L30 106 L38 106 L38 116 L54 104 L74 122 L74 140 L0 140 Z" fill="#2E2A40"/><rect x="58" y="116" width="5" height="6" fill="#F2C46A"/>'
                 + ''.join(f'<path d="M{x} {y} l-4 10" stroke="#DCE3F2" stroke-width="1.2" opacity="0.6" stroke-linecap="round"/>' for x, y in ((40, 20), (66, 14), (90, 26), (54, 44), (80, 50), (28, 58), (62, 70), (44, 86), (24, 96), (88, 34), (100, 18), (36, 110)))
                 + ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#FFFFFF" opacity="0.45"/>' for x, y in ((70, 30), (50, 62), (30, 88), (86, 44)))
                 + '</g><rect x="0" y="48" width="110" height="44" fill="none" stroke="#F1E6D2" stroke-width="5" transform="rotate(-51.3 55 70)"/>'
                 '<path d="M55 48 L55 92" stroke="#F1E6D2" stroke-width="3" transform="rotate(-51.3 55 70)"/>'
                 f'<path d="M176 0 L0 220" stroke="{beam}" stroke-width="10"/>')
        # small sign with a lantern
        top = ('<rect x="170" y="14" width="130" height="42" rx="6" fill="#2C3B3C"/>'
               f'<path d="M182 24 L190 24 M186 20 L186 24" stroke="#D9B45A" stroke-width="1.6" stroke-linecap="round"/><rect x="180" y="24" width="12" height="18" rx="2" fill="#F2C46A" stroke="#D9B45A" stroke-width="1.6"/><path d="M180 30 L192 30 M186 24 L186 42" stroke="#B8893A" stroke-width="1"/><rect x="179" y="42" width="14" height="3" rx="1" fill="#D9B45A"/>'
               '<text x="246" y="33" font-family="Inter" font-weight="800" font-size="8.6" fill="#F3EAD8" text-anchor="middle" letter-spacing="0.9">LANTERN STREET</text>'
               '<text x="246" y="47" font-family="Inter" font-weight="600" font-size="6.5" fill="#E8B86A" text-anchor="middle" letter-spacing="3">LOFT</text>')
        # plot board: index cards joined by red string (right, top)
        cork = ('<rect x="312" y="12" width="122" height="106" rx="4" fill="#8E6A48"/><rect x="316" y="16" width="114" height="98" rx="2" fill="#CFA676"/>'
                '<text x="373" y="27" font-family="Inter" font-weight="800" font-size="6.6" fill="#5A3F22" text-anchor="middle" letter-spacing="1.5">CHAPTER MAP</text>')
        cards = [(320, 34, -3), (358, 32, 2), (396, 35, -2), (322, 74, 2), (360, 76, -2), (397, 73, 3)]
        cc = ["#FFFFFF", "#F6E7A8", "#FFFFFF", "#DCE9F2", "#FFFFFF", "#F7D9CF"]
        for i, (x, y, r) in enumerate(cards):
            cork += (f'<g transform="rotate({r} {x+15} {y+12})"><rect x="{x}" y="{y}" width="30" height="24" rx="1.5" fill="{cc[i]}"/>'
                     f'<text x="{x+4}" y="{y+9}" font-family="Inter" font-weight="800" font-size="5" fill="#3A3A48">{i+1}</text>'
                     + ''.join(f'<rect x="{x+4}" y="{y+12+k*4}" width="{(20, 16, 22)[(i+k) % 3]}" height="1.6" rx="0.8" fill="#9AA0AA"/>' for k in range(3)) + '</g>')
        pins = [(x + 15, y + 3) for x, y, r in cards]
        order = [3, 0, 4, 1, 5, 2]
        cork += f'<path d="M{" L".join(f"{pins[k][0]} {pins[k][1]}" for k in order)}" stroke="{a}" stroke-width="1.4" fill="none"/>'
        cork += ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{a}"/>' for x, y in pins)
        # shelf with a sleeping cat on a cushion and a small plant, then a shelf of books (right)
        sh = ('<rect x="316" y="148" width="120" height="5" rx="2" fill="#7A5638"/>'
              '<ellipse cx="358" cy="144" rx="30" ry="6" fill="#4E7C82"/><ellipse cx="358" cy="142" rx="27" ry="4" fill="#5F9298"/>'
              '<path d="M378 140 C392 140 394 128 384 126" stroke="#D98A4A" stroke-width="5" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="362" cy="132" rx="22" ry="11" fill="#D98A4A"/><path d="M350 126 Q362 120 374 126" stroke="#B86E34" stroke-width="2" fill="none"/><path d="M356 136 Q364 132 372 136" stroke="#B86E34" stroke-width="2" fill="none"/>'
              '<circle cx="342" cy="134" r="9" fill="#D98A4A"/><path d="M335 128 L334 119 L341 125 Z M344 125 L350 119 L349 128 Z" fill="#D98A4A"/><path d="M336 126 L336 122 M347 124 L348 121" stroke="#F0B89A" stroke-width="1.5"/>'
              '<path d="M337 134 Q339 136 341 134 M343 134 Q345 136 347 134" stroke="#5A3A22" stroke-width="1.2" fill="none" stroke-linecap="round"/><circle cx="342" cy="138" r="1" fill="#C0605A"/>'
              '<text x="330" y="118" font-family="Inter" font-weight="700" font-size="6" fill="#7A6A8E" opacity="0.8">z</text><text x="324" y="112" font-family="Inter" font-weight="700" font-size="4.5" fill="#7A6A8E" opacity="0.6">z</text>'
              '<path d="M404 148 L406 132 L424 132 L426 148 Z" fill="#C4673A"/><path d="M410 132 Q404 118 398 116 M415 132 Q415 116 418 110 M420 132 Q428 120 432 120" stroke="#5E8F5A" stroke-width="2" fill="none"/>'
              + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="#5E8F5A" transform="rotate({r} {x} {y})"/>' for x, y, r in ((400, 118, 30), (418, 112, -80), (430, 121, -20), (408, 124, 50)))
              + '<rect x="316" y="214" width="120" height="5" rx="2" fill="#7A5638"/>')
        x = 320
        for w, hh, col in ((10, 40, "#2F4A6A"), (8, 34, "#C8323A"), (12, 44, "#3F6B4E"), (9, 30, "#E6C27A"), (11, 38, "#6B4A7A"), (7, 32, "#D9D2C2"), (10, 42, "#24323F")):
            sh += f'<rect x="{x}" y="{214-hh}" width="{w}" height="{hh}" rx="1" fill="{col}"/><path d="M{x+1.5} {218-hh+6} L{x+w-1.5} {218-hh+6} M{x+1.5} {214-6} L{x+w-1.5} {214-6}" stroke="#FFFFFF" stroke-width="1.2" opacity="0.35"/>'
            x += w + 1.5
        sh += '<rect x="402" y="176" width="11" height="40" rx="1" fill="#B5543A" transform="rotate(16 402 214)"/><rect x="420" y="186" width="12" height="28" rx="1" fill="#E3D6BE"/><rect x="418" y="180" width="16" height="6" rx="1" fill="#4E7C82"/>'
        glow = '<circle cx="220" cy="220" r="160" fill="#FFF4DC" opacity="0.18"/>'
        # desk: lamp and laptop (left), manuscript stack with pencil and mug (right)
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#7A5638"/><rect x="0" y="284" width="{PW}" height="10" fill="#94704C"/><rect x="0" y="294" width="{PW}" height="4" fill="#5E4128"/>'
                '<path d="M64 222 L34 300 L104 300 Z" fill="#FFE9A8" opacity="0.18"/>'
                '<rect x="8" y="278" width="26" height="6" rx="3" fill="#2F3A36"/><path d="M20 278 L26 226 L58 206" stroke="#2F3A36" stroke-width="3.5" fill="none" stroke-linejoin="round"/>'
                '<circle cx="26" cy="226" r="3.5" fill="#2F3A36"/><path d="M52 200 L76 214 L68 226 L46 212 Z" fill="#3F6B4E"/><ellipse cx="57" cy="219" rx="12" ry="3" fill="#FFE9A8" transform="rotate(32 57 219)"/>'
                '<rect x="38" y="238" width="66" height="42" rx="4" fill="#2B2F36"/><rect x="42" y="242" width="58" height="34" rx="2" fill="#FBF8F1"/>'
                '<text x="47" y="251" font-family="Inter" font-weight="800" font-size="6" fill="#2C3B3C" letter-spacing="0.6">DRAFT 2</text>'
                f'<rect x="80" y="246" width="16" height="6" rx="1.5" fill="{a}" opacity="0.85"/>'
                + ''.join(f'<rect x="47" y="{y}" width="{w}" height="2.4" rx="1.2" fill="#A8AEB8"/>' for y, w in ((256, 46), (261, 40), (266, 44), (271, 26)))
                + '<rect x="74" y="269.5" width="1.4" height="5" fill="#2C3B3C"/>'
                '<rect x="32" y="279" width="78" height="6" rx="2" fill="#9EA3AA"/>'
                # manuscript stack and pencil
                + ''.join(f'<rect x="{344+d}" y="{280-k*4}" width="58" height="5" rx="1" fill="{("#F4EFE4", "#FFFFFF", "#EFE8DA", "#FFFFFF")[k]}" stroke="#D2C8B4" stroke-width="0.8"/>' for k, d in enumerate((0, 2, -1, 1)))
                + '<rect x="345" y="252" width="58" height="16" rx="1" fill="#FFFFFF" stroke="#D2C8B4" stroke-width="0.8"/>'
                '<text x="374" y="260" font-family="Inter" font-weight="800" font-size="4.6" fill="#3A3A48" text-anchor="middle" letter-spacing="0.6">CHAPTER 7</text>'
                '<rect x="356" y="263" width="36" height="1.6" rx="0.8" fill="#A8AEB8"/>'
                '<g transform="translate(0 10) rotate(-5 380 262)"><rect x="356" y="259" width="44" height="4" rx="1" fill="#E6B43C"/><path d="M400 259 L407 261 L400 263 Z" fill="#E9CFA4"/><path d="M405 260.4 L407 261 L405 261.6 Z" fill="#2A2A30"/><rect x="352" y="259" width="5" height="4" rx="1" fill="#E89AA0"/></g>'
                # mug
                f'<rect x="412" y="262" width="18" height="22" rx="3" fill="#4E7C82"/><path d="M430 268 Q437 273 430 279" stroke="#4E7C82" stroke-width="2.5" fill="none"/>'
                '<path d="M417 257 q3 -6 0 -12 M424 257 q3 -6 0 -12" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.55"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{slope}{top}{cork}{sh}{desk}'''
    if c["room"] == "site_cabin":
        a = c["accent"]; nv = c["yoke"]
        # wall panel seams
        seams = ''.join(f'<path d="M{x} 0 L{x} 284" stroke="#A9A291" stroke-width="2" opacity="0.5"/>' for x in (110, 330))
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="{nv}"/>'
               f'<path d="M160 46 L170 24 L180 46 Z" fill="{a}"/><path d="M164 46 L170 34 L176 46" fill="none" stroke="{nv}" stroke-width="2"/>'
               '<text x="234" y="33" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">REDBANK</text>'
               f'<text x="234" y="47" font-family="Inter" font-weight="600" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="1.2">ELMFIELD PRIMARY · EXT.</text>')
        # window onto the site: the old school, the new extension in scaffold, a tower crane
        win = ('<rect x="8" y="18" width="104" height="170" rx="4" fill="#F1EFE8"/>'
               '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9CBE4"/><stop offset="1" stop-color="#E6EEF2"/></linearGradient></defs>'
               '<rect x="14" y="24" width="92" height="158" rx="2" fill="url(#sky)"/>'
               # crane
               '<path d="M74 34 L74 150" stroke="#E0B21E" stroke-width="4"/><path d="M71 34 L77 34 M71 60 L77 50 M71 80 L77 70 M71 100 L77 90 M71 120 L77 110 M71 140 L77 130" stroke="#C49A12" stroke-width="1.2"/>'
               '<path d="M20 40 L104 40" stroke="#E0B21E" stroke-width="3.5"/><path d="M74 28 L74 40 M74 28 L30 40 M74 28 L100 40" stroke="#C49A12" stroke-width="1.2"/>'
               '<rect x="84" y="40" width="10" height="7" fill="#3A3F48"/><path d="M42 40 L42 76" stroke="#3A3F48" stroke-width="1"/><rect x="37" y="76" width="10" height="5" fill="#E8762B"/>'
               # existing school (brick) and the new extension in scaffold
               '<rect x="14" y="120" width="40" height="62" fill="#B5553A"/><path d="M12 120 L56 120 L34 104 Z" fill="#6E3A2C"/>'
               + ''.join(f'<rect x="{x}" y="{y}" width="9" height="10" fill="#DDEAF2"/>' for x in (19, 37) for y in (130, 152))
               + '<rect x="58" y="128" width="48" height="54" fill="#C9C3B5"/>'
               + ''.join(f'<path d="M{x} 118 L{x} 182" stroke="#5A6270" stroke-width="1.6"/>' for x in (58, 70, 82, 94, 106))
               + ''.join(f'<path d="M56 {y} L106 {y}" stroke="#5A6270" stroke-width="1.6"/>' for x in (0,) for y in (128, 146, 164))
               + '<path d="M58 146 L70 128 M70 164 L82 146 M82 146 L94 128" stroke="#5A6270" stroke-width="1"/>'
               '<rect x="14" y="176" width="92" height="6" fill="#8A8F7A"/>'
               '<path d="M60 24 L60 182 M14 102 L106 102" stroke="#F1EFE8" stroke-width="4"/>'
               '<rect x="2" y="186" width="116" height="9" rx="2" fill="#D8D3C6"/>')
        # 3-WEEK LOOK-AHEAD programme (right, top)
        la = ('<rect x="316" y="14" width="118" height="104" rx="3" fill="#FFFFFF" stroke="#9AA0A8" stroke-width="1.2"/>'
              f'<text x="324" y="28" font-family="Inter" font-weight="800" font-size="6.4" fill="{nv}" letter-spacing="1">3-WEEK LOOK-AHEAD</text>'
              f'<path d="M324 32 L398 32" stroke="{a}" stroke-width="2"/>'
              + ''.join(f'<text x="{352+i*27}" y="42" font-family="Inter" font-weight="700" font-size="5.5" fill="#5A6470" text-anchor="middle">W{i+1}</text><path d="M{340+i*27} 45 L{340+i*27} 112" stroke="#E1E4E8" stroke-width="1"/>' for i in range(3)))
        for i, (x0, w, col) in enumerate(((340, 30, "#5B8DC9"), (352, 40, "#E8762B"), (366, 30, "#5E9F6A"), (378, 36, "#5B8DC9"), (392, 30, "#C9A227"), (400, 26, "#E8762B"))):
            y = 49 + i * 10.5
            la += f'<rect x="324" y="{y+1}" width="12" height="4" rx="1" fill="#C3C8CF"/><rect x="{x0}" y="{y}" width="{w}" height="6.5" rx="2" fill="{col}"/>'
        la += '<path d="M372 45 L372 112" stroke="#D64545" stroke-width="1.4" stroke-dasharray="2 2"/>'
        # hooks with a white hard hat and a spare hi-vis (right, middle)
        hk = ('<rect x="322" y="134" width="108" height="6" rx="2" fill="#7A6A52"/>'
              '<path d="M404 140 L404 150" stroke="#3A3F48" stroke-width="3" stroke-linecap="round"/>'
              '<path d="M386 150 L404 146 L422 150 L428 224 L380 224 Z" fill="#D7E33A"/><path d="M382 182 L426 182 M381 198 L427 198" stroke="#C7CDD3" stroke-width="5"/><path d="M404 146 L404 224" stroke="#B5C11F" stroke-width="2"/>')
        # drawing rolls in a bin (left, low)
        rolls = ('<rect x="8" y="234" width="44" height="50" rx="3" fill="#4A5160"/>'
                 + ''.join(f'<rect x="{x}" y="{y}" width="9" height="{284-y}" rx="4" fill="{col}"/><ellipse cx="{x+4.5}" cy="{y}" rx="4.5" ry="2.5" fill="#FFFFFF" opacity="0.7"/>'  for x, y, col in ((10, 210, "#EEF2F6"), (20, 202, "#DCE8F2"), (30, 214, "#F3EEDC"), (40, 206, "#EEF2F6")))
                 + '<rect x="8" y="250" width="44" height="34" rx="3" fill="#4A5160"/>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#8C7A5E"/><rect x="0" y="284" width="{PW}" height="10" fill="#A8946F"/><rect x="0" y="294" width="{PW}" height="4" fill="#6E5E44"/>'
                # white hard hat on the desk
                '<path d="M58 280 C58 254 70 244 82 244 C94 244 106 254 106 280 Z" fill="#F7F7F4"/><path d="M52 281 L112 281" stroke="#E2E2DC" stroke-width="6" stroke-linecap="round"/>'
                '<path d="M82 245 L82 276" stroke="#E2E2DC" stroke-width="5"/><path d="M66 262 C68 254 72 250 76 248" stroke="#FFFFFF" stroke-width="3" fill="none" stroke-linecap="round"/>'
                # laptop with SITE DIARY (right)
                '<rect x="336" y="226" width="94" height="56" rx="4" fill="#2A2E36"/><rect x="340" y="230" width="86" height="48" rx="2" fill="#F6F8FA"/>'
                f'<text x="346" y="240" font-family="Inter" font-weight="800" font-size="5.5" fill="{nv}" letter-spacing="0.6">SITE DIARY · TUE</text>'
                + ''.join(f'<rect x="346" y="{y}" width="{w}" height="3" rx="1.5" fill="#B6BFC9"/>' for y, w in ((246, 70), (252, 58), (258, 66), (264, 44)))
                + f'<rect x="392" y="268" width="28" height="7" rx="2" fill="{a}"/><text x="406" y="273.4" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle">CHECK</text>'
                '<rect x="330" y="282" width="106" height="5" rx="2" fill="#3A3F48"/>'
                # mug
                f'<rect x="306" y="262" width="16" height="22" rx="3" fill="{nv}"/><path d="M322 268 Q328 272 322 278" stroke="{nv}" stroke-width="2.5" fill="none"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{seams}<circle cx="220" cy="210" r="160" fill="#FFFFFF" opacity="0.2"/>
        {top}{win}{la}{hk}{rolls}{desk}'''
    if c["room"] == "consulting_room":
        a = c["accent"]; t = c["top"]; g = c["gold"]
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="{t}"/>'
               '<path d="M166 50 L169 27 L175 27 L178 50 Z" fill="#F4EFE6"/><rect x="168.5" y="34" width="7" height="4" fill="#C4673A"/><rect x="168" y="42" width="8" height="4" fill="#C4673A"/>'
               f'<path d="M167 27 L172 21 L177 27 Z" fill="{g}"/><path d="M178 23 L192 18 M178 25 L192 28" stroke="{g}" stroke-width="1.6" stroke-linecap="round" opacity="0.9"/>'
               '<text x="238" y="34" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">HARBOURLIGHT</text>'
               f'<text x="238" y="48" font-family="Inter" font-weight="600" font-size="6.5" fill="{g}" text-anchor="middle" letter-spacing="2.2">PSYCHOLOGY</text>')
        # window onto a calm harbour with a small lighthouse (left)
        win = ('<rect x="10" y="16" width="104" height="176" rx="5" fill="#F4EFE6"/>'
               '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFDCE6"/><stop offset="1" stop-color="#F3E3C6"/></linearGradient></defs>'
               '<rect x="17" y="23" width="90" height="162" rx="2" fill="url(#sky)"/>'
               '<circle cx="80" cy="70" r="11" fill="#F7D79A" opacity="0.9"/>'
               '<rect x="17" y="118" width="90" height="67" fill="#7FA9B5"/>'
               + ''.join(f'<path d="M{x} {y} q6 -3 12 0" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.5"/>' for x, y in ((24, 132), (56, 140), (78, 128), (34, 158), (70, 166), (44, 176)))
               + '<path d="M17 118 L40 108 L52 112 L60 118 Z" fill="#6E8C72"/>'
               '<path d="M36 110 L38 88 L43 88 L45 110 Z" fill="#FFFFFF"/><rect x="37.5" y="94" width="6" height="4" fill="#C4673A"/><path d="M36 88 L40.5 82 L45 88 Z" fill="#C4673A"/>'
               '<path d="M61 92 L106 92 M62 23 L62 185" stroke="#F4EFE6" stroke-width="5"/>'
               '<rect x="4" y="190" width="116" height="9" rx="2" fill="#E9E1D2"/>')
        # trailing plant on the sill
        pl = ('<path d="M44 190 L48 172 L76 172 L80 190 Z" fill="#C4673A"/><path d="M46 178 L78 178" stroke="#A9532C" stroke-width="2"/>'
              + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="5" fill="{col}" transform="rotate({r} {x} {y})"/>' for x, y, r, col in ((54, 164, -30, "#5E8F5A"), (66, 158, 10, "#4E7D4C"), (76, 166, 40, "#5E8F5A"), (60, 170, 0, "#6FA16A"), (84, 180, 60, "#4E7D4C")))
              + '<path d="M80 184 C92 196 96 212 92 230 M46 184 C36 200 34 218 40 236" stroke="#4E7D4C" stroke-width="2" fill="none"/>'
              + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3.5" fill="#5E8F5A" transform="rotate({r} {x} {y})"/>' for x, y, r in ((92, 204, 70), (94, 220, 100), (36, 206, -70), (36, 224, -100))))
        # THIS WEEK planner (right, top)
        wk = ('<rect x="308" y="14" width="126" height="104" rx="4" fill="#FFFFFF" stroke="#9FAE9C" stroke-width="1.2"/>'
              f'<text x="320" y="29" font-family="Inter" font-weight="800" font-size="7" fill="{t}" letter-spacing="1.4">THIS WEEK</text>'
              f'<path d="M320 33 L376 33" stroke="{a}" stroke-width="2"/>')
        days = "MTWTF"
        blocks = (((0, "#9CC3B4"), (2, "#9CC3B4"), (4, "#E9C9A0")), ((1, "#B9C7E3"), (3, "#9CC3B4")), ((0, "#9CC3B4"), (2, "#E9C9A0"), (3, "#9CC3B4")),
                  ((1, "#9CC3B4"), (2, "#9CC3B4"), (4, "#F2B8A0")), ((0, "#D8C8E8"), (2, "#D8C8E8"), (3, "#E9C9A0")))
        for i, d in enumerate(days):
            x = 318 + i * 23
            wk += f'<text x="{x+9}" y="46" font-family="Inter" font-weight="700" font-size="6.5" fill="#5A6470" text-anchor="middle">{d}</text>'
            wk += f'<rect x="{x}" y="50" width="18" height="60" rx="2" fill="#F3F5F1"/>'
            for r, col in blocks[i]:
                wk += f'<rect x="{x+1.5}" y="{52+r*11.5}" width="15" height="9" rx="1.5" fill="{col}"/>'
        # framed print of soft hills and sun (right, middle)
        pr = ('<rect x="318" y="130" width="106" height="78" rx="3" fill="#8A6A44"/><rect x="324" y="136" width="94" height="66" fill="#F6F0E4"/>'
              '<circle cx="392" cy="158" r="10" fill="#E9B872"/>'
              '<path d="M324 188 Q350 160 378 180 Q398 164 418 178 L418 202 L324 202 Z" fill="#9CC3B4"/>'
              '<path d="M324 196 Q356 178 386 194 Q404 186 418 192 L418 202 L324 202 Z" fill="#4F7466"/>')
        # shelf with books, a small clock and a box of tissues (right, lower)
        sh = '<rect x="308" y="250" width="128" height="5" rx="2" fill="#8A6A44"/>'
        for i, (w, hgt, col) in enumerate(((10, 30, "#4F7466"), (8, 26, "#C4673A"), (11, 32, "#2F4A6A"), (9, 24, "#D4A94A"), (10, 29, "#7A5C8E"))):
            sh += f'<rect x="{312+sum(v[0]+2 for v in ((10,),(8,),(11,),(9,),(10,))[:i])}" y="{250-hgt}" width="{w}" height="{hgt}" rx="1" fill="{col}"/>'
        sh += ('<circle cx="384" cy="234" r="14" fill="#F6F0E4" stroke="#8A6A44" stroke-width="3"/><path d="M384 234 L384 225 M384 234 L391 237" stroke="#2A2D33" stroke-width="2" stroke-linecap="round"/>'
               '<rect x="404" y="232" width="28" height="18" rx="2" fill="#9CC3B4"/><path d="M412 232 Q418 222 424 232" fill="#FFFFFF" stroke="#E2E6E0" stroke-width="1"/>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#9A7A58"/><rect x="0" y="284" width="{PW}" height="10" fill="#B8956E"/><rect x="0" y="294" width="{PW}" height="4" fill="#7C5E40"/>'
                # lamp (left)
                '<path d="M24 284 L44 284 L40 278 L28 278 Z" fill="#2F3A36"/><path d="M34 278 L34 236" stroke="#2F3A36" stroke-width="3"/>'
                '<path d="M18 238 L50 238 L42 214 L26 214 Z" fill="#E9DCC0"/><ellipse cx="34" cy="240" rx="18" ry="3" fill="#F7E7B8" opacity="0.8"/>'
                # notebook and pen
                '<rect x="58" y="268" width="44" height="16" rx="2" fill="#4F7466" transform="rotate(-6 80 276)"/><rect x="60" y="268" width="4" height="16" fill="#3D5D51" transform="rotate(-6 80 276)"/>'
                f'<rect x="64" y="262" width="40" height="3.5" rx="1.5" fill="{g}" transform="rotate(-12 84 264)"/>'
                # laptop with a draft note awaiting review (right)
                '<rect x="338" y="226" width="92" height="56" rx="4" fill="#2A2E36"/><rect x="342" y="230" width="84" height="48" rx="2" fill="#F6F8FA"/>'
                f'<text x="348" y="240" font-family="Inter" font-weight="800" font-size="5.5" fill="{t}" letter-spacing="0.6">DRAFT NOTE</text>'
                + ''.join(f'<rect x="348" y="{y}" width="{w}" height="3" rx="1.5" fill="#B6BFC9"/>' for y, w in ((246, 70), (252, 62), (258, 66), (264, 48)))
                + f'<rect x="388" y="268" width="32" height="7" rx="2" fill="{a}"/><text x="404" y="273.4" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle">REVIEW</text>'
                '<rect x="332" y="282" width="104" height="5" rx="2" fill="#3A3F48"/>'
                # mug of tea
                '<rect x="310" y="262" width="16" height="22" rx="3" fill="#C4673A"/><path d="M326 268 Q332 272 326 278" stroke="#C4673A" stroke-width="2.5" fill="none"/>'
                '<path d="M314 258 q3 -6 0 -12 M321 258 q3 -6 0 -12" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.6"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="210" r="160" fill="#FFFFFF" opacity="0.2"/>
        {top}{win}{pl}{wk}{pr}{desk}'''
    if c["room"] == "neighbourhood_office":
        a = c["gold"]; nv = c["outfit"]
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="{nv}"/>'
               f'<path d="M166 24 L176 28 L176 38 Q176 46 166 50 Q156 46 156 38 L156 28 Z" fill="{a}"/><path d="M160 38 Q166 33 172 38" stroke="{nv}" stroke-width="2" fill="none"/><path d="M160 43 Q166 38 172 43" stroke="{nv}" stroke-width="2" fill="none"/>'
               '<text x="236" y="34" font-family="Inter" font-weight="800" font-size="9.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">HARBOUR VALE</text>'
               f'<text x="236" y="48" font-family="Inter" font-weight="600" font-size="6" fill="{a}" text-anchor="middle" letter-spacing="1.6">NEIGHBOURHOOD TEAM</text>')
        # cork board with a map of the station car park and pins at the bike racks (left)
        mp = ('<rect x="12" y="16" width="116" height="200" rx="5" fill="#8A6A44"/><rect x="17" y="21" width="106" height="190" rx="3" fill="#C99E68"/>'
              '<rect x="24" y="30" width="92" height="126" rx="2" fill="#F4F1E8"/>'
              '<path d="M24 46 L116 46 M24 52 L116 52" stroke="#5A5F6A" stroke-width="2"/>'
              + ''.join(f'<path d="M{x} 44 L{x} 54" stroke="#5A5F6A" stroke-width="1.5"/>' for x in range(28, 116, 7))
              + '<rect x="32" y="64" width="76" height="56" rx="2" fill="#DCE1E6"/>'
              + ''.join(f'<rect x="{x}" y="{y}" width="12" height="7" rx="1" fill="#B9C2CC"/>' for x in (36, 52, 68, 84) for y in (68, 82, 106))
              + '<rect x="36" y="94" width="66" height="7" fill="#F4F1E8"/>'
              '<rect x="86" y="124" width="24" height="22" rx="2" fill="#CFE3D6" stroke="#4E8C6A" stroke-width="1.2"/>'
              + ''.join(f'<path d="M{x} 128 L{x} 142" stroke="#4E8C6A" stroke-width="1.5"/>' for x in (91, 97, 103))
              + ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#D23B3B"/><circle cx="{x-1}" cy="{y-1}" r="1" fill="#FFFFFF" opacity="0.7"/>' for x, y in ((92, 126), (102, 132), (96, 140), (106, 144)))
              + '<text x="70" y="40" font-family="Inter" font-weight="800" font-size="6" fill="#2A3040" text-anchor="middle" letter-spacing="0.8">STATION CAR PARK</text>'
              '<rect x="26" y="164" width="40" height="38" fill="#FFF3A8" transform="rotate(-4 46 183)"/><path d="M31 174 L60 172 M31 182 L56 180 M31 190 L58 188" stroke="#7A7040" stroke-width="1.6"/>'
              '<rect x="74" y="164" width="40" height="38" fill="#BFE3F0" transform="rotate(3 94 183)"/><path d="M79 174 L108 176 M79 182 L102 184 M79 190 L106 192" stroke="#3E6A7A" stroke-width="1.6"/>'
              '<circle cx="46" cy="166" r="2.5" fill="#2E8C83"/><circle cx="94" cy="166" r="2.5" fill="#D23B3B"/>')
        # community bike-security poster (right, top)
        po = ('<rect x="308" y="14" width="126" height="98" rx="4" fill="#FFFFFF" stroke="#9FB2B0" stroke-width="1.2"/>'
              f'<rect x="308" y="14" width="126" height="18" rx="4" fill="{a}"/>'
              f'<text x="371" y="26.5" font-family="Inter" font-weight="800" font-size="6.5" fill="{nv}" text-anchor="middle" letter-spacing="1">LOCK IT · MARK IT · LOG IT</text>'
              f'<circle cx="346" cy="74" r="15" fill="none" stroke="{nv}" stroke-width="3.5"/><circle cx="396" cy="74" r="15" fill="none" stroke="{nv}" stroke-width="3.5"/>'
              f'<path d="M346 74 L362 50 L388 50 L396 74 M362 50 L372 74 L388 50 M372 74 L346 74 M358 44 L368 44 M388 50 L386 42 L394 42" stroke="{nv}" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
              '<path d="M366 82 L366 72 Q372 64 378 72 L378 82" stroke="#D23B3B" stroke-width="3" fill="none"/><rect x="362" y="80" width="20" height="14" rx="2" fill="#D23B3B"/>'
              '<text x="371" y="106" font-family="Inter" font-weight="700" font-size="5.5" fill="#4A5260" text-anchor="middle">Residents meeting · Thursday 7pm</text>')
        # handover whiteboard (right, middle)
        wb = ('<rect x="308" y="122" width="126" height="92" rx="4" fill="#F7F9FA" stroke="#8A97A4" stroke-width="2"/>'
              f'<text x="320" y="138" font-family="Inter" font-weight="800" font-size="7" fill="{nv}" letter-spacing="1.4">HANDOVER</text>'
              '<path d="M320 142 L380 142" stroke="#2E8C83" stroke-width="2"/>')
        for i, (w, done) in enumerate(((84, True), (70, True), (90, False), (60, False))):
            y = 154 + i * 15
            wb += (f'<rect x="320" y="{y-6}" width="8" height="8" rx="1.5" fill="none" stroke="#5A6470" stroke-width="1.3"/>'
                   + (f'<path d="M321 {y-2} L324 {y+1} L328 {y-5}" stroke="#2E8C83" stroke-width="1.8" fill="none"/>' if done else '')
                   + f'<rect x="334" y="{y-4}" width="{w}" height="4" rx="2" fill="{"#9AA6B2" if done else "#3E5A8A"}"/>')
        wb += '<rect x="396" y="206" width="22" height="6" rx="2" fill="#2E8C83"/><rect x="372" y="206" width="20" height="6" rx="2" fill="#D23B3B"/>'
        # shelf with radios on a charging dock and file trays (right, lower)
        shelf = '<rect x="308" y="250" width="126" height="5" rx="2" fill="#6E7C88"/>'
        shelf += '<rect x="312" y="238" width="62" height="12" rx="2" fill="#2A2D33"/>'
        for x in (316, 336, 356):
            shelf += f'<rect x="{x}" y="214" width="14" height="28" rx="3" fill="#1A1C20"/><rect x="{x+9}" y="202" width="3" height="14" rx="1" fill="#1A1C20"/><rect x="{x+3}" y="220" width="8" height="6" rx="1" fill="#6FA8C9"/><circle cx="{x+7}" cy="246" r="1.6" fill="#4FD17A"/>'
        shelf += f'<rect x="382" y="230" width="46" height="9" rx="1" fill="{nv}"/><rect x="382" y="241" width="46" height="9" rx="1" fill="#2E8C83"/><rect x="386" y="226" width="36" height="5" fill="#FFFFFF"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#7C8A86"/><rect x="0" y="284" width="{PW}" height="10" fill="#9AA8A4"/><rect x="0" y="294" width="{PW}" height="4" fill="#5E6A66"/>'
                # laptop showing a report draft with a highlighted [Insert]
                '<rect x="12" y="226" width="88" height="56" rx="4" fill="#2A2E36"/><rect x="16" y="230" width="80" height="48" rx="2" fill="#F6F8FA"/>'
                f'<rect x="22" y="235" width="40" height="4" rx="2" fill="{nv}"/>'
                + ''.join(f'<rect x="22" y="{y}" width="{w}" height="3" rx="1.5" fill="#B6BFC9"/>' for y, w in ((244, 66), (250, 58), (262, 62), (268, 44)))
                + f'<rect x="40" y="254" width="34" height="7" rx="1.5" fill="{a}"/><text x="57" y="259.6" font-family="Inter" font-weight="800" font-size="5" fill="{nv}" text-anchor="middle">[Insert]</text>'
                '<rect x="6" y="282" width="100" height="5" rx="2" fill="#3A3F48"/>'
                # mug
                '<rect x="110" y="262" width="16" height="22" rx="3" fill="#2E8C83"/><path d="M110 268 Q104 272 110 278" stroke="#2E8C83" stroke-width="2.5" fill="none"/>'
                # peaked cap (right)
                f'<path d="M348 270 Q350 244 386 242 Q422 244 424 270 Z" fill="{nv}"/><rect x="346" y="266" width="80" height="9" rx="3" fill="#E9ECEF"/>'
                + ''.join(f'<rect x="{x}" y="266" width="5" height="4.5" fill="{nv}"/><rect x="{x+5}" y="270.5" width="5" height="4.5" fill="{nv}"/>' for x in range(348, 424, 10))
                + '<path d="M350 275 Q386 290 422 275 L418 283 Q386 294 354 283 Z" fill="#0B1222"/>'
                '<path d="M386 246 L392 250 L390 258 L382 258 L380 250 Z" fill="#C9D1DA"/>'
                # D-lock
                '<path d="M296 284 L296 262 Q296 246 312 246 Q328 246 328 262 L328 284" stroke="#3A3F48" stroke-width="5" fill="none"/><rect x="290" y="272" width="44" height="12" rx="4" fill="#E0B23C"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="210" r="160" fill="#FFFFFF" opacity="0.18"/>
        {top}{mp}{po}{wb}{shelf}{desk}'''
    if c["room"] == "crew_room":
        a = c["accent"]; nv = c["navy"]
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="{nv}"/>'
               f'<path d="M156 38 Q164 30 172 34 L184 28 Q178 36 176 40 L170 44 Q162 42 156 38 Z" fill="{a}"/><path d="M168 36 L160 46 L166 44 Z" fill="{a}"/>'
               '<text x="236" y="34" font-family="Inter" font-weight="800" font-size="9.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">KESTREL COAST</text>'
               f'<text x="236" y="48" font-family="Inter" font-weight="600" font-size="6.5" fill="{a}" text-anchor="middle" letter-spacing="2.2">CREW ROOM</text>')
        # window onto a dusk runway with a departing jet (left)
        win = ('<rect x="12" y="16" width="116" height="200" rx="6" fill="#5C6670"/>'
               '<rect x="18" y="22" width="104" height="188" rx="3" fill="url(#sky)"/>'
               '<circle cx="96" cy="128" r="12" fill="#FFD9A0" opacity="0.9"/>'
               '<path d="M18 150 L122 150 L122 210 L18 210 Z" fill="#2B3240"/>'
               '<path d="M60 150 L80 150 L118 210 L22 210 Z" fill="#3E4654"/>'
               + ''.join(f'<rect x="{70-0.2*(y-150):.1f}" y="{y}" width="{0.6+0.04*(y-150):.1f}" height="{3+0.08*(y-150):.1f}" fill="#F4F2EC"/>' for y in (154, 166, 182, 200))
               + ''.join(f'<circle cx="{60-0.63*(y-150):.1f}" cy="{y}" r="1.6" fill="#FFD27A"/><circle cx="{80+0.63*(y-150):.1f}" cy="{y}" r="1.6" fill="#FFD27A"/>' for y in (156, 168, 182, 198))
               + '<g transform="rotate(-14 56 70)"><path d="M30 70 L84 66 Q92 66 92 70 Q92 74 84 74 L30 72 Z" fill="#F4F6F8"/>'
               '<path d="M54 70 L42 54 L48 54 L66 69 Z M54 72 L44 86 L50 86 L66 72 Z" fill="#DDE3EA"/><path d="M32 70 L26 58 L32 58 L40 70 Z" fill="' + a + '"/></g>'
               '<rect x="12" y="112" width="116" height="5" fill="#5C6670"/><rect x="66" y="16" width="5" height="134" fill="#5C6670"/>')
        # study plan calendar for the sim check (right, top)
        cal = ('<rect x="308" y="14" width="126" height="98" rx="4" fill="#FFFFFF" stroke="#AEB8C2" stroke-width="1.2"/>'
               f'<rect x="308" y="14" width="126" height="16" rx="4" fill="{nv}"/>'
               '<text x="371" y="25.5" font-family="Inter" font-weight="800" font-size="6.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">STUDY PLAN · SIM CHECK</text>')
        for r in range(4):
            for k in range(7):
                x = 314 + k * 17; y = 36 + r * 18
                cal += f'<rect x="{x}" y="{y}" width="14" height="14" rx="2" fill="#EEF1F5"/>'
                n = r * 7 + k
                if n < 17: cal += f'<path d="M{x+3} {y+7} L{x+6} {y+10} L{x+11} {y+4}" stroke="#3E9C5A" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
                elif n < 24: cal += f'<rect x="{x+3}" y="{y+6}" width="8" height="2.5" rx="1" fill="#8FA7C9"/>'
        cal += f'<circle cx="{314+3*17+7}" cy="{36+3*18+7}" r="9" fill="none" stroke="{a}" stroke-width="2.2"/><circle cx="{314+3*17+7}" cy="{36+3*18+7}" r="3.5" fill="{a}"/>'
        # instrument-panel study poster (right, middle)
        inst = (f'<rect x="308" y="122" width="126" height="92" rx="4" fill="{nv}"/>'
                '<text x="371" y="134" font-family="Inter" font-weight="800" font-size="6" fill="#C9D3DC" text-anchor="middle" letter-spacing="1.6">SYSTEMS STUDY</text>')
        for i, (x, y) in enumerate([(330, 158), (371, 158), (412, 158), (330, 194), (371, 194), (412, 194)]):
            inst += f'<circle cx="{x}" cy="{y}" r="15" fill="#0E1424" stroke="#5A6680" stroke-width="2"/>'
            if i == 1:
                inst += f'<clipPath id="ai"><circle cx="{x}" cy="{y}" r="13"/></clipPath><g clip-path="url(#ai)"><rect x="{x-14}" y="{y-14}" width="28" height="14" fill="#3E7CC9"/><rect x="{x-14}" y="{y}" width="28" height="14" fill="#8A5A34"/></g><path d="M{x-9} {y} L{x-3} {y} M{x+3} {y} L{x+9} {y}" stroke="{a}" stroke-width="2.5"/>'
            else:
                ang = [40, 0, -60, 120, 200, 300][i]
                import math
                ex = x + 10 * math.cos(math.radians(ang - 90)); ey = y + 10 * math.sin(math.radians(ang - 90))
                inst += ''.join(f'<path d="M{x+12*math.cos(math.radians(t)):.1f} {y+12*math.sin(math.radians(t)):.1f} L{x+9.5*math.cos(math.radians(t)):.1f} {y+9.5*math.sin(math.radians(t)):.1f}" stroke="#C9D3DC" stroke-width="1"/>' for t in range(0, 360, 45))
                inst += f'<path d="M{x} {y} L{ex:.1f} {ey:.1f}" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="2" fill="{a}"/>'
        # shelf with study binders (right, lower)
        shelf = '<rect x="308" y="250" width="126" height="5" rx="2" fill="#7A8696"/>'
        for x, w, col in ((314, 16, nv), (332, 14, a), (348, 18, "#3E7CC9"), (368, 14, "#8E3B3B"), (384, 16, nv)):
            shelf += f'<rect x="{x}" y="220" width="{w}" height="30" rx="2" fill="{col}"/><rect x="{x+3}" y="226" width="{w-6}" height="7" rx="1" fill="#FFFFFF" opacity="0.8"/>'
        shelf += '<rect x="404" y="222" width="20" height="28" rx="3" fill="#5A6680" transform="rotate(12 414 250)"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#8C96A3"/><rect x="0" y="284" width="{PW}" height="10" fill="#A9B3BF"/><rect x="0" y="294" width="{PW}" height="4" fill="#6E7884"/>'
                # tablet with a flashcard
                '<rect x="12" y="234" width="80" height="52" rx="6" fill="#22262B"/><rect x="17" y="239" width="70" height="42" rx="2" fill="#F4F6F9"/>'
                f'<rect x="24" y="244" width="56" height="26" rx="3" fill="#FFFFFF" stroke="{a}" stroke-width="1.5"/><text x="52" y="261" font-family="Inter" font-weight="800" font-size="11" fill="{nv}" text-anchor="middle">Q?</text>'
                f'<rect x="38" y="273" width="28" height="5" rx="2.5" fill="{nv}"/>'
                # coffee mug
                f'<rect x="96" y="262" width="16" height="22" rx="3" fill="{a}"/><path d="M96 268 Q90 272 96 278" stroke="{a}" stroke-width="2.5" fill="none"/>'
                # pilot cap and headset (right)
                f'<path d="M344 268 Q348 244 384 242 Q420 244 424 268 Z" fill="{nv}"/><rect x="342" y="266" width="84" height="8" rx="3" fill="{a}"/>'
                f'<path d="M346 274 Q384 290 422 274 L418 282 Q384 294 350 282 Z" fill="#0B1222"/>'
                f'<path d="M378 248 L384 244 L390 248 L388 256 L380 256 Z" fill="{a}"/><path d="M372 252 L396 252" stroke="{a}" stroke-width="1.5"/>'
                '<path d="M300 284 C300 258 334 258 334 284" stroke="#3A3F48" stroke-width="5" fill="none"/>'
                '<rect x="294" y="272" width="12" height="16" rx="5" fill="#2A2E36"/><rect x="328" y="272" width="12" height="16" rx="5" fill="#2A2E36"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E4A7A"/><stop offset="0.6" stop-color="#C98A7A"/><stop offset="1" stop-color="#F2B36A"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="210" r="160" fill="#FFFFFF" opacity="0.16"/>
        {top}{win}{cal}{inst}{shelf}{desk}'''
    if c["room"] == "salon":
        a = c["accent"]; o = c["outfit"]
        top = ('<rect x="146" y="14" width="148" height="44" rx="6" fill="#2E3A35"/>'
               + ''.join(f'<ellipse cx="{166+7*__import__("math").cos(__import__("math").radians(t)):.1f}" cy="{36+7*__import__("math").sin(__import__("math").radians(t)):.1f}" rx="5" ry="3.4" fill="{a}" transform="rotate({t} {166+7*__import__("math").cos(__import__("math").radians(t)):.1f} {36+7*__import__("math").sin(__import__("math").radians(t)):.1f})"/>' for t in range(0, 360, 40))
               + '<circle cx="166" cy="36" r="4.5" fill="#C1531F"/>'
               '<text x="238" y="35" font-family="Inter" font-weight="800" font-size="9.5" fill="#F6EDE3" text-anchor="middle" letter-spacing="1.2">MARIGOLD LANE</text>'
               f'<text x="238" y="48" font-family="Inter" font-weight="600" font-size="6.5" fill="{a}" text-anchor="middle" letter-spacing="2.4">HAIR STUDIO</text>')
        # styling-station mirror with vanity bulbs and a chair back reflected (left)
        mir = ('<rect x="14" y="18" width="112" height="206" rx="56" fill="#C9A464"/><rect x="20" y="24" width="100" height="194" rx="50" fill="#D6E6E8"/>'
               '<path d="M36 70 L70 36 M34 100 L94 40 M60 120 L104 76" stroke="#FFFFFF" stroke-width="5" opacity="0.55" stroke-linecap="round"/>'
               '<rect x="40" y="168" width="60" height="50" rx="16" fill="#3A3438" opacity="0.55"/><rect x="62" y="150" width="16" height="22" rx="4" fill="#3A3438" opacity="0.45"/>'
               + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#FFF4D6" stroke="#C9A464" stroke-width="1.5"/>' for x in (8, 132) for y in range(70, 226, 26)))
        # hair-colour shade chart, dark brown to copper, copper ringed (right, top)
        shades = ["#24160F", "#3E2A1F", "#5A3A26", "#7A4A2C", "#9A5A32", "#B8693A", "#C97B45", "#D99A62"]
        chart = ('<rect x="308" y="14" width="126" height="84" rx="4" fill="#FBF7F2" stroke="#C9B4A6" stroke-width="1.2"/>'
                 '<text x="371" y="26" font-family="Inter" font-weight="800" font-size="6.5" fill="#6B5A50" text-anchor="middle" letter-spacing="1.6">SHADE CHART</text>'
                 '<rect x="314" y="30" width="114" height="5" rx="2" fill="#8A7A70"/>'
                 + ''.join(f'<path d="M{318+i*14} 35 L{328+i*14} 35 L{325+i*14} 82 Q{323+i*14} 88 {321+i*14} 82 Z" fill="{col}"/>' for i, col in enumerate(shades))
                 + f'<rect x="397" y="31" width="16" height="60" rx="5" fill="none" stroke="{a}" stroke-width="2"/>')
        # product shelves: bottles, jars and rolled towels (right)
        sh = '<rect x="308" y="128" width="126" height="5" rx="2" fill="#8E6A52"/><rect x="308" y="190" width="126" height="5" rx="2" fill="#8E6A52"/>'
        for x, w, hh, col, cap in ((314, 14, 26, "#2E3A35", "#C9A464"), (331, 12, 22, a, "#2E3A35"), (346, 16, 28, "#F6EDE3", "#2E3A35"), (365, 12, 20, o, "#F6EDE3"), (380, 14, 26, "#2E3A35", "#C9A464"), (397, 12, 22, a, "#2E3A35"), (412, 16, 28, "#F6EDE3", o)):
            sh += f'<rect x="{x}" y="{128-hh}" width="{w}" height="{hh}" rx="3" fill="{col}"/><rect x="{x+w/2-3}" y="{128-hh-6}" width="6" height="7" rx="1.5" fill="{cap}"/><rect x="{x+2}" y="{128-hh+8}" width="{w-4}" height="6" rx="1" fill="#FFFFFF" opacity="0.45"/>'
        sh += ''.join(f'<rect x="{x}" y="174" width="20" height="16" rx="4" fill="{col}"/><rect x="{x-1}" y="170" width="22" height="6" rx="2" fill="#3A3438"/>' for x, col in ((314, "#F6EDE3"), (338, "#E7C9B5")))
        sh += ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{col}"/><circle cx="{x}" cy="{y}" r="3.5" fill="none" stroke="#FFFFFF" stroke-width="1.2" opacity="0.6"/>' for x, y, col in ((376, 181, "#FFFFFF"), (395, 181, "#E9DCD2"), (414, 181, "#FFFFFF"), (385, 165, "#E9DCD2"), (404, 165, "#FFFFFF")))
        # hairdryer hanging on a hook
        dry = ('<rect x="372" y="200" width="6" height="8" rx="2" fill="#8A7A70"/><path d="M375 208 L375 214" stroke="#3A3438" stroke-width="2"/>'
               '<rect x="350" y="214" width="62" height="26" rx="13" fill="#3A3438"/><rect x="408" y="218" width="16" height="18" rx="3" fill="#2A2A2E"/>'
               '<circle cx="363" cy="227" r="8" fill="#55505A"/><circle cx="363" cy="227" r="3" fill="#2A2A2E"/>'
               '<rect x="378" y="236" width="14" height="30" rx="5" fill="#3A3438"/><rect x="381" y="244" width="8" height="4" rx="2" fill="{0}"/>'
               '<path d="M385 266 C386 276 360 274 352 282" stroke="#3A3438" stroke-width="2" fill="none"/>').format(a)
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#B98B66"/><rect x="0" y="284" width="{PW}" height="10" fill="#D2A882"/><rect x="0" y="294" width="{PW}" height="4" fill="#94694A"/>'
                # booking tablet with a day of coloured appointments
                '<rect x="12" y="236" width="80" height="50" rx="6" fill="#26252B"/><rect x="17" y="241" width="70" height="40" rx="2" fill="#FBF8F4"/>'
                + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="7" rx="2" fill="{col}"/>' for x, y, w, col in ((30, 245, 30, o), (30, 254, 46, a), (30, 263, 22, "#7FB59A"), (56, 263, 24, o), (30, 272, 38, "#8FA7C9")))
                + ''.join(f'<rect x="20" y="{y}" width="6" height="2" rx="1" fill="#B9AFA6"/>' for y in (248, 257, 266, 275))
                # tint bowl with brush, spray bottle and a tail comb (right)
                + '<path d="M362 270 L414 270 L408 286 Q388 292 368 286 Z" fill="#2E3A35"/><ellipse cx="388" cy="270" rx="26" ry="5" fill="#B8693A"/>'
                '<rect x="398" y="244" width="5" height="28" rx="2" fill="#26252B" transform="rotate(18 400 270)"/><rect x="396" y="266" width="9" height="6" rx="1" fill="#F6EDE3" transform="rotate(18 400 270)"/>'
                '<rect x="418" y="252" width="16" height="34" rx="5" fill="#D6E6E8" opacity="0.9"/><rect x="421" y="244" width="10" height="9" rx="2" fill="#3A3438"/><path d="M421 246 L414 244" stroke="#3A3438" stroke-width="3"/>'
                f'<rect x="300" y="280" width="54" height="4" rx="2" fill="{a}" transform="rotate(-6 327 282)"/>'
                + ''.join(f'<rect x="{x}" y="276" width="1.6" height="5" fill="{a}" transform="rotate(-6 327 282)"/>' for x in range(304, 330, 3)))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.14"/>
        {top}{mir}{chart}{sh}{dry}{desk}'''
    if c["room"] == "garage_bay":
        a = c["accent"]
        top = ('<rect x="0" y="0" width="440" height="12" fill="#4A535C"/>'
               + ''.join(f'<rect x="{x}" y="12" width="64" height="5" rx="2.5" fill="#FFFFFF" opacity="0.85"/>' for x in (34, 342))
               + '<rect x="146" y="18" width="148" height="34" rx="5" fill="#2B3138"/>'
               f'<path d="M160 44 C154 34 160 24 172 22 C174 34 170 42 160 44 Z" fill="{a}"/><path d="M160 44 L170 28" stroke="#2B3138" stroke-width="1.2"/>'
               '<text x="232" y="34" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">COPPERLEAF</text>'
               '<text x="232" y="46" font-family="Inter" font-weight="600" font-size="7" fill="#C9D3DC" text-anchor="middle" letter-spacing="2">GARAGE</text>')
        # two-post lift with a hatchback raised on it (left)
        lift = ('<rect x="6" y="58" width="12" height="184" fill="#C9B12E"/><rect x="112" y="58" width="12" height="184" fill="#C9B12E"/>'
                '<rect x="6" y="58" width="12" height="8" fill="#2B3138"/><rect x="112" y="58" width="12" height="8" fill="#2B3138"/>'
                + ''.join(f'<path d="M6 {y} L18 {y-8} M112 {y} L124 {y-8}" stroke="#2B3138" stroke-width="2" opacity="0.5"/>' for y in range(84, 240, 22))
                + '<rect x="14" y="146" width="102" height="6" fill="#5A636C"/>'
                # car body
                '<path d="M10 136 L12 116 Q14 108 24 106 L40 104 L58 84 Q62 80 70 80 L104 80 Q112 80 114 88 L118 104 L120 136 Z" fill="#3E8E9E"/>'
                '<path d="M62 88 L72 86 L74 102 L50 103 Z M78 86 L102 86 Q108 86 109 92 L111 102 L80 102 Z" fill="#CFE6EE"/>'
                '<path d="M10 120 L120 118" stroke="#2F6F7C" stroke-width="2"/><rect x="104" y="108" width="12" height="6" rx="2" fill="#F2D27A"/>'
                '<circle cx="34" cy="138" r="15" fill="#22262B"/><circle cx="34" cy="138" r="7" fill="#9AA3AC"/>'
                '<circle cx="96" cy="138" r="15" fill="#22262B"/><circle cx="96" cy="138" r="7" fill="#9AA3AC"/>'
                f'<circle cx="34" cy="138" r="21" fill="none" stroke="{a}" stroke-width="2.5" stroke-dasharray="4 3"/>')
        # repair order clipboard and red tool chest (right)
        ro = ('<rect x="336" y="56" width="96" height="104" rx="5" fill="#8A6A44"/><rect x="342" y="64" width="84" height="92" rx="2" fill="#FBFBF7"/>'
              '<rect x="368" y="52" width="32" height="12" rx="3" fill="#9AA3AC"/>'
              '<text x="348" y="78" font-family="Inter" font-weight="800" font-size="7.5" fill="#2B3138" letter-spacing="1">RO 0412</text>'
              + ''.join(f'<text x="348" y="{y}" font-family="Inter" font-weight="700" font-size="6" fill="{a}">{t}</text><rect x="348" y="{y+3}" width="{w}" height="2" rx="1" fill="#8A939C"/>' for y, t, w in ((94, 'CONCERN', 64), (114, 'CAUSE', 52), (134, 'CORRECTION', 60)))
              + '<path d="M402 112 L406 116 L414 106" stroke="#3E9C5A" stroke-width="2" fill="none"/>')
        chest = ('<rect x="338" y="170" width="94" height="116" rx="4" fill="#C2342C"/><rect x="338" y="170" width="94" height="8" rx="3" fill="#9E2822"/>'
                 + ''.join(f'<rect x="344" y="{y}" width="82" height="{h}" rx="2" fill="#D4433A"/><rect x="368" y="{y+h/2-1.5}" width="34" height="3" rx="1.5" fill="#E8E8E8"/>' for y, h in ((182, 14), (200, 14), (218, 18), (240, 22)))
                 + '<path d="M386 166 Q398 150 412 166" stroke="#5A636C" stroke-width="3" fill="none"/><rect x="398" y="156" width="26" height="12" rx="2" fill="#5A636C"/>')
        # tyre stack against the wall behind the lift post
        floor = ('<rect x="0" y="236" width="440" height="56" fill="#8E989F" opacity="0.35"/>'
                 + ''.join(f'<rect x="{x}" y="228" width="12" height="8" fill="{col}"/>' for x, col in zip(range(0, 440, 12), ['#E2C33A', '#2B3138'] * 40)))
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#4E5862"/><rect x="0" y="284" width="{PW}" height="10" fill="#76828D"/><rect x="0" y="294" width="{PW}" height="4" fill="#363E46"/>'
                # diagnostic tablet with a live-data trace
                '<rect x="12" y="238" width="76" height="48" rx="6" fill="#22262B"/><rect x="17" y="243" width="66" height="38" rx="2" fill="#10202C"/>'
                '<path d="M20 272 L28 268 L34 256 L40 274 L46 262 L52 266 L58 252 L64 270 L70 264 L80 266" stroke="#7EE787" stroke-width="1.6" fill="none"/>'
                '<rect x="20" y="246" width="28" height="5" rx="1" fill="#2C4A63"/><rect x="82" y="276" width="18" height="8" rx="2" fill="#5A636C"/>'
                # the worn ball joint part
                '<circle cx="104" cy="272" r="9" fill="#7A8088"/><rect x="100" y="256" width="8" height="12" fill="#5A636C"/><path d="M96 280 L112 280 L110 286 L98 286 Z" fill="#5A636C"/>'
                '<path d="M99 268 Q104 264 109 268" stroke="#B5523A" stroke-width="1.6" fill="none"/>'
                # torque wrench and shop rag on the right
                '<path d="M344 278 L428 262" stroke="#9AA3AC" stroke-width="6" stroke-linecap="round"/><circle cx="428" cy="262" r="6" fill="#7A8088"/>'
                '<rect x="344" y="272" width="26" height="10" rx="3" fill="#22262B" transform="rotate(-11 357 277)"/>'
                f'<path d="M380 286 Q386 270 398 274 Q408 266 418 276 Q424 284 420 288 Z" fill="{a}"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="170" r="160" fill="url(#g)"/>
        {top}{floor}{lift}{ro}{chest}{desk}'''
    if c["room"] == "design_studio" and "stripe" in c:  # language_learner's studio; DESIGNER (no stripe) uses the original design_studio below
        a = c["accent"]; o = c["outfit"]; nv = c["stripe"]; tl = c["earrings_stud"]
        # studio sign
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="#2F3B35"/>'
               f'<path d="M160 46 L170 24 L180 46 Z" fill="{tl}"/><path d="M166 46 L174 30 L182 46 Z" fill="#7FB59A"/>'
               f'<text x="236" y="34" font-family="Inter" font-weight="800" font-size="10" fill="#F3EDE1" text-anchor="middle" letter-spacing="1.4">FERNHILL</text>'
               f'<text x="236" y="47" font-family="Inter" font-weight="600" font-size="6" fill="{a}" text-anchor="middle" letter-spacing="2">STUDIO · DUBLIN</text>')
        # two speech-bubble wall decals: English and German greetings
        bub = (f'<rect x="148" y="70" width="74" height="22" rx="11" fill="#FFFFFF" opacity="0.92"/><path d="M164 92 L160 102 L174 92 Z" fill="#FFFFFF" opacity="0.92"/>'
               f'<text x="185" y="85" font-family="Inter" font-weight="700" font-size="8" fill="{nv}" text-anchor="middle">Good morning!</text>'
               f'<rect x="222" y="98" width="72" height="22" rx="11" fill="{a}"/><path d="M276 120 L282 130 L268 120 Z" fill="{a}"/>'
               f'<text x="258" y="113" font-family="Inter" font-weight="700" font-size="8" fill="#2F2A20" text-anchor="middle">Guten Morgen!</text>')
        # word wall: cork board with four German / English cards (left)
        words = (('die Frist', 'deadline'), ('das Angebot', 'quote'), ('der Termin', 'appointment'), ('das Muster', 'sample'))
        cork = ('<rect x="8" y="14" width="124" height="134" rx="4" fill="#B98E5E"/><rect x="12" y="18" width="116" height="126" rx="2" fill="#CDA474"/>'
                '<text x="70" y="30" font-family="Inter" font-weight="800" font-size="7" fill="#5A3F22" text-anchor="middle" letter-spacing="1.6">WORD WALL</text>')
        cc = ["#FFFFFF", "#F6E7A8", "#DCEFE6", "#F7D9CF"]
        for i, (de, en) in enumerate(words):
            x = 16 + (i % 2) * 57; y = 36 + (i // 2) * 54; rot = (-3, 2, 3, -2)[i]
            cork += (f'<g transform="rotate({rot} {x+26} {y+24})"><rect x="{x}" y="{y}" width="53" height="46" rx="2" fill="{cc[i]}"/>'
                     f'<text x="{x+26.5}" y="{y+20}" font-family="Inter" font-weight="800" font-size="6.6" fill="{nv}" text-anchor="middle">{de}</text>'
                     f'<path d="M{x+12} {y+26} L{x+41} {y+26}" stroke="#B9A98E" stroke-width="0.8"/>'
                     f'<text x="{x+26.5}" y="{y+36}" font-family="Inter" font-weight="600" font-size="6" fill="#6B5E4C" text-anchor="middle">{en}</text></g>'
                     f'<circle cx="{x+26}" cy="{y+3}" r="2.6" fill="{(o, tl, a, nv)[i]}"/>')
        # the seven-rung ladder poster (left, below)
        lad = (f'<rect x="8" y="156" width="124" height="80" rx="3" fill="#FBF8F2" stroke="#BFB29C" stroke-width="1.2"/>'
               f'<path d="M22 230 L22 164 M38 230 L38 164" stroke="{nv}" stroke-width="2.4" stroke-linecap="round"/>')
        labs = ["SMALL TALK", "MY WORDS", "LISTENING", "EMAIL", "CALLS", "MEETINGS", "PRESENTING"]
        for i, lab in enumerate(labs):
            y = 225 - i * 9.3
            hl = i == 3
            lad += (f'<path d="M22 {y:.1f} L38 {y:.1f}" stroke="{a if hl else nv}" stroke-width="{2.6 if hl else 1.6}"/>'
                    f'<text x="46" y="{y+2.2:.1f}" font-family="Inter" font-weight="{800 if hl else 600}" font-size="5.6" fill="{o if hl else "#5C574D"}">{i+1}  {lab}</text>')
        lad += f'<path d="M112 168 L114.5 173 L120 173.5 L116 177 L117 182.5 L112 179.8 L107 182.5 L108 177 L104 173.5 L109.5 173 Z" fill="{a}"/>'
        # fabric and colour swatch board (right, top)
        sw = '<rect x="310" y="14" width="122" height="104" rx="4" fill="#F7F3EC" stroke="#BFB29C" stroke-width="1.2"/>'
        sw += '<text x="371" y="27" font-family="Inter" font-weight="800" font-size="6.5" fill="#5C574D" text-anchor="middle" letter-spacing="1.6">SAMPLES</text>'
        scol = ["#2E8C83", "#D9A441", "#B5532F", "#7FB59A", "#26345A", "#E7C9B5", "#9A8F7E", "#C46A6A", "#3F5F4A"]
        for i, sc in enumerate(scol):
            x = 318 + (i % 3) * 37; y = 33 + (i // 3) * 27
            sw += f'<rect x="{x}" y="{y}" width="32" height="22" rx="2" fill="{sc}"/>'
            if i in (1, 4, 6): sw += ''.join(f'<path d="M{x+4+k*6} {y+2} L{x+4+k*6} {y+20}" stroke="#FFFFFF" stroke-width="1" opacity="0.25"/>' for k in range(5))
            if i in (2, 8): sw += ''.join(f'<circle cx="{x+6+(k%4)*7}" cy="{y+6+(k//4)*9}" r="1.6" fill="#FFFFFF" opacity="0.3"/>' for k in range(8))
        # shelf with sample books, a paint-chip fan and a vase (right)
        sh = ('<rect x="308" y="190" width="126" height="6" rx="2" fill="#8E6A48"/>'
              + ''.join(f'<rect x="{x}" y="{196-hh}" width="{w}" height="{hh}" rx="1.5" fill="{bc}"/>' for x, w, hh, bc in ((316, 12, 48, nv), (329, 10, 42, "#7FB59A"), (340, 14, 50, o), (355, 9, 38, "#D9C7A8")))
              + ''.join(f'<rect x="{392}" y="{150}" width="9" height="40" rx="2" fill="{fc}" transform="rotate({d} 396 188)"/>' for d, fc in ((-40, "#2E8C83"), (-20, "#7FB59A"), (0, "#E6B43C"), (20, "#D9813F"), (40, "#B5532F")))
              + '<circle cx="396" cy="188" r="2.5" fill="#5C574D"/>'
              + '<path d="M368 190 Q362 176 368 166 L378 166 Q384 176 378 190 Z" fill="#E7E1D6"/><path d="M372 166 Q366 146 360 138 M374 166 Q376 146 384 136" stroke="#5E7F57" stroke-width="2" fill="none"/>'
              + '<circle cx="360" cy="138" r="3" fill="#E6B43C"/><circle cx="384" cy="136" r="3" fill="#E6B43C"/>')
        glow = '<circle cx="220" cy="220" r="160" fill="#FFFFFF" opacity="0.10"/>'
        # desk: laptop with a voice-practice screen, notebook and headphones
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#C7A27A"/><rect x="0" y="284" width="{PW}" height="10" fill="#DAB993"/><rect x="0" y="294" width="{PW}" height="4" fill="#A3815B"/>'
                '<rect x="14" y="240" width="88" height="40" rx="4" fill="#2B2F36"/><rect x="18" y="244" width="80" height="32" rx="2" fill="#F4F1EA"/>'
                f'<rect x="8" y="279" width="100" height="6" rx="2" fill="#9EA3AA"/>'
                f'<circle cx="30" cy="260" r="7" fill="{tl}"/><rect x="28" y="255" width="4" height="7" rx="2" fill="#FFFFFF"/><path d="M27 260 Q30 265 33 260 M30 263 L30 265" stroke="#FFFFFF" stroke-width="1" fill="none"/>'
                + ''.join(f'<rect x="{42+k*5}" y="{260-hh/2}" width="3" height="{hh}" rx="1.5" fill="{nv if k % 3 else a}"/>' for k, hh in enumerate((6, 12, 18, 10, 20, 14, 8, 16, 10, 5, 12)))
                + f'<rect x="352" y="266" width="64" height="18" rx="2" fill="{nv}"/><rect x="352" y="266" width="6" height="18" fill="#1B2440"/><rect x="363" y="270" width="48" height="10" rx="1.5" fill="#F3EDE1"/>'
                '<text x="387" y="277.6" font-family="Inter" font-weight="800" font-size="5.8" fill="#26345A" text-anchor="middle" letter-spacing="0.6">WORTSCHATZ</text>'
                f'<rect x="420" y="279" width="16" height="3.5" rx="1.5" fill="{o}" transform="rotate(-8 428 281)"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{top}{bub}{cork}{lad}{sw}{sh}{desk}'''
    if c["room"] == "admin_office":
        a = c["accent"]; o = c["outfit"]
        # studio sign with a larkspur sprig
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="#F7F5EE"/><rect x="146" y="14" width="148" height="44" rx="6" fill="none" stroke="{o}" stroke-width="2"/>'
               '<path d="M168 50 L168 22" stroke="#4E7A55" stroke-width="2" stroke-linecap="round"/>'
               + ''.join(f'<circle cx="{168+dx}" cy="{y}" r="{r}" fill="#6C63B5"/>' for dx, y, r in ((-4, 26, 3), (4, 30, 3.2), (-4, 34, 3.4), (4, 38, 3.4), (-4, 42, 3.2)))
               + f'<text x="236" y="35" font-family="Inter" font-weight="800" font-size="10" fill="{o}" text-anchor="middle" letter-spacing="1.2">LARKSPUR</text>'
               '<text x="236" y="48" font-family="Inter" font-weight="600" font-size="6.5" fill="#6B6A5E" text-anchor="middle" letter-spacing="2.4">STUDIO</text>')
        # wall planner for December (left)
        cal = ('<rect x="8" y="14" width="124" height="118" rx="4" fill="#FFFFFF" stroke="#9A9C8A" stroke-width="1.5"/>'
               f'<rect x="8" y="14" width="124" height="18" rx="4" fill="{o}"/><text x="70" y="27" font-family="Inter" font-weight="800" font-size="8" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">DECEMBER</text>')
        cols = {(1, 0): "#E2A93B", (3, 1): "#6C63B5", (4, 1): "#6C63B5", (0, 2): "#D9644A", (2, 3): o, (5, 2): "#E2A93B", (1, 4): "#6C63B5"}
        for r in range(5):
            for k in range(7):
                x = 13 + k * 16.6; y = 37 + r * 18.6
                cal += f'<rect x="{x:.1f}" y="{y:.1f}" width="15" height="17" rx="1.5" fill="#F1F0E8"/>'
                cal += f'<text x="{x+2:.1f}" y="{y+6:.1f}" font-family="Inter" font-weight="700" font-size="4.5" fill="#8A8B7C">{r*7+k+1 if r*7+k < 31 else ""}</text>'
                if (k, r) in cols: cal += f'<rect x="{x+1.5:.1f}" y="{y+8.5:.1f}" width="12" height="5" rx="1.5" fill="{cols[(k, r)]}"/>'
        # pinboard: itinerary, ticket and sticky notes (left, below planner)
        pin = ('<rect x="8" y="142" width="124" height="80" rx="4" fill="#C9A47A"/><rect x="12" y="146" width="116" height="72" rx="2" fill="#D8B58A"/>'
               '<rect x="18" y="152" width="40" height="52" rx="1" fill="#FFFFFF" transform="rotate(-3 38 178)"/>'
               + ''.join(f'<rect x="22" y="{y}" width="{w}" height="2.4" rx="1" fill="#8A8B7C" transform="rotate(-3 38 178)"/>' for y, w in ((166, 30), (172, 24), (178, 30), (184, 20), (190, 28)))
               + f'<text x="38" y="161" font-family="Inter" font-weight="800" font-size="5" fill="{o}" text-anchor="middle" transform="rotate(-3 38 178)">TRAVEL</text>'
               '<rect x="64" y="154" width="58" height="22" rx="2" fill="#EAF2F6" transform="rotate(4 93 165)"/><path d="M104 154 L104 176" stroke="#8AA6B6" stroke-width="1" stroke-dasharray="2 2" transform="rotate(4 93 165)"/>'
               '<path d="M74 166 L92 162 M86 159 L92 162 L86 166" stroke="#3E6E8E" stroke-width="1.8" fill="none" stroke-linecap="round" transform="rotate(4 93 165)"/>'
               '<rect x="66" y="184" width="24" height="24" fill="#F6E27A" transform="rotate(-5 78 196)"/><rect x="96" y="186" width="24" height="24" fill="#F4A6B4" transform="rotate(6 108 198)"/>'
               '<path d="M70 192 L84 191 M70 198 L82 197 M100 194 L114 195 M100 200 L110 201" stroke="#6B5A3A" stroke-width="1.6" stroke-linecap="round"/>'
               + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{f}"/>' for x, y, f in ((38, 152, "#D9644A"), (93, 155, "#3E6E8E"), (78, 185, "#4E7A55"), (108, 187, "#6C63B5"))))
        # two clocks: office and client time zones (top right)
        clocks = ''
        for cx, lab, hh in ((340, "OFFICE", 60), (404, "CLIENT", 300)):
            clocks += (f'<circle cx="{cx}" cy="34" r="20" fill="#FFFFFF" stroke="#3A3D36" stroke-width="3"/>'
                       + ''.join(f'<rect x="{cx-1}" y="17" width="2" height="4" fill="#3A3D36" transform="rotate({d} {cx} 34)"/>' for d in range(0, 360, 30))
                       + f'<path d="M{cx} 34 L{cx} 21" stroke="#3A3D36" stroke-width="2" stroke-linecap="round"/><path d="M{cx} 34 L{cx} 25" stroke="#3A3D36" stroke-width="3" stroke-linecap="round" transform="rotate({hh} {cx} 34)"/><circle cx="{cx}" cy="34" r="2" fill="{a}"/>'
                       f'<text x="{cx}" y="66" font-family="Inter" font-weight="800" font-size="6.5" fill="#4A4D44" text-anchor="middle" letter-spacing="1">{lab}</text>')
        # shelf of seven tabbed binders, numbered 1 to 7 (right)
        shelf = '<rect x="306" y="78" width="128" height="6" rx="2" fill="#8E6A48"/><rect x="306" y="196" width="128" height="8" rx="2" fill="#8E6A48"/><rect x="306" y="78" width="4" height="126" fill="#8E6A48"/><rect x="430" y="78" width="4" height="126" fill="#8E6A48"/>'
        bcols = ["#D9644A", "#E2A93B", o, "#3E6E8E", "#6C63B5", "#4E7A55", "#B5475E"]
        for i, bc in enumerate(bcols):
            x = 312 + i * 17
            shelf += (f'<rect x="{x}" y="96" width="15" height="100" rx="2" fill="{bc}"/><rect x="{x+3}" y="110" width="9" height="26" rx="1.5" fill="#FFFFFF" opacity="0.9"/>'
                      f'<text x="{x+7.5}" y="128" font-family="Inter" font-weight="800" font-size="9" fill="{bc}" text-anchor="middle">{i+1}</text>'
                      f'<circle cx="{x+7.5}" cy="176" r="3.5" fill="none" stroke="#FFFFFF" stroke-width="1.6" opacity="0.7"/>'
                      f'<rect x="{x+13}" y="{100 + i*12}" width="5" height="9" rx="1" fill="#F7F5EE"/>')
        shelf += '<rect x="312" y="90" width="118" height="4" fill="#000000" opacity="0.08"/>'
        # window light
        glow = f'<circle cx="220" cy="210" r="150" fill="#FFFFFF" opacity="0.10"/>'
        # desk: in-tray, desk phone, mug of pens, plant and a sticky pad
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#B89870"/><rect x="0" y="284" width="{PW}" height="10" fill="#CDB08A"/><rect x="0" y="294" width="{PW}" height="4" fill="#94764F"/>'
                # in-tray with papers
                '<rect x="10" y="262" width="62" height="10" rx="2" fill="#4A4D44"/><rect x="14" y="254" width="54" height="9" fill="#FFFFFF"/><rect x="14" y="252" width="54" height="2" fill="#E4E2D8"/>'
                '<rect x="10" y="274" width="62" height="10" rx="2" fill="#4A4D44"/><rect x="16" y="268" width="50" height="6" fill="#F4F1E6"/>'
                '<text x="41" y="282" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">IN</text>'
                # desk phone
                '<path d="M80 284 L84 256 L124 256 L128 284 Z" fill="#2E302C"/><rect x="88" y="250" width="32" height="10" rx="5" fill="#3E413B"/>'
                + ''.join(f'<rect x="{92+k*8}" y="{264+r*6}" width="5" height="3.5" rx="1" fill="#9A9C8A"/>' for k in range(3) for r in range(3))
                + f'<rect x="114" y="264" width="7" height="4" rx="1" fill="{a}"/>'
                # mug with pens
                + f'<rect x="328" y="252" width="22" height="32" rx="4" fill="{o}"/><path d="M350 260 Q360 262 358 272 Q356 278 350 278" stroke="{o}" stroke-width="3.5" fill="none"/>'
                '<rect x="332" y="234" width="3" height="22" fill="#3E6E8E" transform="rotate(-8 333 250)"/><rect x="338" y="230" width="3" height="26" fill="#D9644A"/><rect x="344" y="236" width="3" height="20" fill="#2E302C" transform="rotate(10 345 250)"/>'
                # plant
                '<path d="M368 284 L372 262 L398 262 L402 284 Z" fill="#C97A52"/>'
                + ''.join(f'<path d="M385 262 Q{385+dx*0.5} {246} {385+dx} {232+abs(dx)//2}" stroke="#4E7A55" stroke-width="5" fill="none" stroke-linecap="round"/>' for dx in (-14, -5, 4, 13))
                # sticky pad and pen
                + '<rect x="408" y="270" width="26" height="14" rx="1" fill="#F6E27A"/><rect x="408" y="268" width="26" height="3" fill="#E9D35E"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{top}{cal}{pin}{clocks}{shelf}{desk}'''
    if c["room"] == "front_desk":
        a = c["accent"]; o = c["outfit"]
        # walnut wainscot panels and a picture rail
        panels = (''.join(f'<rect x="{x}" y="236" width="40" height="48" rx="2" fill="none" stroke="#000000" stroke-opacity="0.18" stroke-width="2"/>' for x in range(6, 440, 48))
                  + '<rect x="0" y="230" width="440" height="4" fill="#000000" opacity="0.18"/>')
        # hotel sign with a wave logo
        top = (f'<rect x="146" y="14" width="148" height="44" rx="6" fill="#1E1612"/><rect x="150" y="18" width="140" height="36" rx="4" fill="none" stroke="{a}" stroke-width="1.5"/>'
               f'<path d="M164 40 Q170 33 176 40 T188 40" stroke="{a}" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M164 46 Q170 39 176 46 T188 46" stroke="#7FB7C9" stroke-width="2" fill="none" stroke-linecap="round"/>'
               f'<text x="238" y="36" font-family="Inter" font-weight="800" font-size="8.5" fill="{a}" text-anchor="middle" letter-spacing="0.8">SALTMARSH INN</text>'
               '<text x="238" y="48" font-family="Inter" font-weight="600" font-size="6.5" fill="#E9DCC6" text-anchor="middle" letter-spacing="2">RECEPTION</text>')
        # wall clock reading two o'clock (top left)
        clock = (f'<circle cx="46" cy="34" r="22" fill="#F4ECDD" stroke="{a}" stroke-width="3"/>'
                 + ''.join(f'<rect x="45" y="15" width="2" height="5" fill="#3A2A20" transform="rotate({d} 46 34)"/>' for d in range(0, 360, 30))
                 + '<path d="M46 34 L46 21" stroke="#3A2A20" stroke-width="2" stroke-linecap="round"/><path d="M46 34 L55 29" stroke="#3A2A20" stroke-width="3" stroke-linecap="round"/><circle cx="46" cy="34" r="2.2" fill="#3A2A20"/>')
        # pigeonhole key rack for twelve rooms (left)
        rack = '<rect x="8" y="66" width="122" height="156" rx="4" fill="#3A2820"/>'
        n = 1
        for row in range(4):
            for col in range(3):
                x = 14 + col * 39; y = 72 + row * 37
                rack += f'<rect x="{x}" y="{y}" width="34" height="32" rx="2" fill="#24170F"/><text x="{x+17}" y="{y+9}" font-family="Inter" font-weight="700" font-size="6.5" fill="#E9DCC6" text-anchor="middle">{n}</text>'
                if n not in (3, 7, 8, 11):
                    rack += (f'<circle cx="{x+17}" cy="{y+13}" r="1.6" fill="#8A7A60"/><path d="M{x+17} {y+13} L{x+17} {y+17}" stroke="{a}" stroke-width="1.2"/>'
                             f'<circle cx="{x+17}" cy="{y+19}" r="3" fill="none" stroke="{a}" stroke-width="1.8"/><path d="M{x+17} {y+22} L{x+17} {y+29} M{x+17} {y+26} L{x+20} {y+26} M{x+17} {y+29} L{x+20} {y+29}" stroke="{a}" stroke-width="1.8"/>'
                             f'<path d="M{x+20} {y+17} L{x+28} {y+15} L{x+29} {y+22} L{x+21} {y+23} Z" fill="{o}"/>')
                n += 1
        # night window onto the sea with a moon, stars and a lighthouse (right)
        win = ('<rect x="306" y="66" width="128" height="140" rx="6" fill="#2E2018"/>'
               '<rect x="312" y="72" width="116" height="128" rx="3" fill="#16243F"/>'
               '<rect x="312" y="150" width="116" height="50" fill="#1E3A57"/>'
               '<circle cx="392" cy="98" r="11" fill="#F4ECD0"/><circle cx="397" cy="95" r="10" fill="#16243F"/>'
               + ''.join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#FFFFFF" opacity="0.8"/>' for x, y in ((326, 86), (348, 96), (366, 80), (414, 118), (338, 122), (420, 84)))
               + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="1.8" rx="0.9" fill="#F4ECD0" opacity="0.5"/>' for x, y, w in ((380, 160, 20), (386, 170, 12), (376, 182, 22), (390, 192, 10)))
               + '<path d="M340 150 L344 118 L352 118 L356 150 Z" fill="#E9E4DA"/><rect x="343" y="128" width="10" height="5" fill="#C8352E"/><rect x="342" y="140" width="12" height="5" fill="#C8352E"/>'
               f'<rect x="342" y="110" width="12" height="9" rx="2" fill="{a}"/><path d="M348 112 L312 102 L312 124 Z" fill="{a}" opacity="0.25"/><path d="M332 150 L364 150 L360 146 L336 146 Z" fill="#3A4A5A"/>'
               '<rect x="312" y="134" width="116" height="3" fill="#2E2018"/><rect x="367" y="72" width="6" height="128" fill="#2E2018"/>'
               '<rect x="302" y="200" width="136" height="8" rx="2" fill="#3A2820"/>')
        # warm wall sconce glow
        glow = f'<circle cx="388" cy="252" r="46" fill="{a}" opacity="0.10"/>'
        # reception counter: service bell, arrivals tablet, keycards, a desk lamp and sea lavender
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#6E4A33"/><rect x="0" y="284" width="{PW}" height="10" fill="#8E6446"/><rect x="0" y="294" width="{PW}" height="4" fill="#4E3222"/>'
                f'<rect x="0" y="282" width="{PW}" height="3" fill="{a}" opacity="0.55"/>'
                # bell
                f'<ellipse cx="30" cy="282" rx="20" ry="4" fill="#3A2A20"/><path d="M14 280 Q14 258 30 256 Q46 258 46 280 Z" fill="{a}"/><rect x="28" y="250" width="4" height="7" rx="1.5" fill="#B98A2E"/>'
                '<path d="M20 266 Q24 260 30 259" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.45" stroke-linecap="round"/>'
                # arrivals tablet
                '<rect x="56" y="230" width="66" height="54" rx="5" fill="#1E2026"/><rect x="60" y="234" width="58" height="46" rx="2" fill="#F7F4EE"/>'
                f'<text x="89" y="243" font-family="Inter" font-weight="800" font-size="6.5" fill="{o}" text-anchor="middle" letter-spacing="0.8">ARRIVALS</text>'
                + ''.join(f'<rect x="64" y="{y}" width="8" height="6" rx="1" fill="#E3D6C2"/><text x="68" y="{y+5}" font-family="Inter" font-weight="700" font-size="4.5" fill="#3A2A20" text-anchor="middle">{r}</text><rect x="75" y="{y+2}" width="{w}" height="2.2" rx="1" fill="#8A8070"/>' for y, r, w in ((248, 4, 30), (257, 9, 24), (266, 12, 32)))
                + '<path d="M108 249 L110 251 L114 246" stroke="#3E9C5A" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
                # keycard holder
                + f'<rect x="326" y="262" width="34" height="22" rx="3" fill="#3A2820"/><rect x="330" y="252" width="12" height="18" rx="2" fill="{o}"/><rect x="344" y="254" width="12" height="16" rx="2" fill="#F4ECDD"/>'
                f'<path d="M333 256 Q336 253 339 256" stroke="{a}" stroke-width="1.4" fill="none"/>'
                # desk lamp with warm shade
                + f'<rect x="384" y="280" width="30" height="5" rx="2" fill="#B98A2E"/><rect x="397" y="236" width="4" height="46" fill="#B98A2E"/>'
                '<path d="M380 238 L418 238 L410 216 L388 216 Z" fill="#2F5A4E"/><path d="M384 238 L414 238" stroke="#F7E2A8" stroke-width="2"/>'
                f'<path d="M382 240 L416 240 L436 282 L362 282 Z" fill="{a}" opacity="0.12"/>'
                # bud vase of sea lavender
                + '<rect x="420" y="262" width="12" height="22" rx="5" fill="#7FB7C9"/>'
                + ''.join(f'<path d="M426 262 Q{426+dx*0.4} {250} {426+dx} {238+abs(dx)}" stroke="#5E7F52" stroke-width="1.4" fill="none"/><circle cx="{426+dx}" cy="{238+abs(dx)}" r="2.6" fill="#A58BC9"/>' for dx in (-8, -3, 2, 7)))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFD9A0" stop-opacity="0.28"/><stop offset="1" stop-color="#FFD9A0" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="170" r="160" fill="url(#g)"/>
        {panels}{glow}{top}{clock}{rack}{win}{desk}'''
    if c["room"] == "test_bay":
        a = c["accent"]
        # sign strip at the top
        top = ('<rect x="0" y="0" width="440" height="12" fill="#5A6470"/>'
               + ''.join(f'<rect x="{x}" y="12" width="64" height="5" rx="2.5" fill="#FFFFFF" opacity="0.85"/>' for x in (40, 336))
               + f'<rect x="150" y="20" width="140" height="30" rx="5" fill="#2A3544"/><rect x="150" y="20" width="10" height="30" rx="3" fill="{a}"/>'
               '<text x="225" y="34" font-family="Inter" font-weight="800" font-size="9.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">TEST BAY 2</text>'
               '<text x="225" y="45" font-family="Inter" font-weight="600" font-size="6.5" fill="#C9D3DC" text-anchor="middle" letter-spacing="1">HALDEN FLUID WORKS</text>')
        # wall monitor with a CAD wireframe of an L-bracket (left)
        cad = ('<rect x="10" y="62" width="142" height="104" rx="6" fill="#1B2028"/><rect x="16" y="68" width="130" height="86" rx="2" fill="#0F2A3F"/>'
               + ''.join(f'<path d="M{x} 68 L{x} 154" stroke="#2C4A63" stroke-width="0.8"/>' for x in range(26, 146, 12))
               + ''.join(f'<path d="M16 {y} L146 {y}" stroke="#2C4A63" stroke-width="0.8"/>' for y in range(78, 154, 12))
               + '<path d="M40 136 L40 92 L56 82 L56 122 L104 122 L118 112 L118 126 L104 136 Z" fill="#7FC8F8" fill-opacity="0.18" stroke="#7FC8F8" stroke-width="1.8" stroke-linejoin="round"/>'
               '<path d="M40 92 L56 82 M56 122 L40 136 M104 122 L104 136" stroke="#7FC8F8" stroke-width="1.2"/>'
               '<circle cx="48" cy="104" r="3.5" fill="none" stroke="#7FC8F8" stroke-width="1.4"/><circle cx="86" cy="129" r="3.5" fill="none" stroke="#7FC8F8" stroke-width="1.4"/>'
               f'<path d="M56 122 Q60 116 66 118" stroke="{a}" stroke-width="2.4" fill="none"/><circle cx="57" cy="121" r="6" fill="none" stroke="{a}" stroke-width="1.4" stroke-dasharray="2 2"/>'
               '<path d="M40 144 L118 144 M40 141 L40 147 M118 141 L118 147" stroke="#C9D3DC" stroke-width="1"/>'
               '<rect x="18" y="70" width="56" height="9" rx="1" fill="#1B2028"/><text x="21" y="77" font-family="Inter" font-weight="700" font-size="6" fill="#C9D3DC">BRACKET_REV_C</text>'
               '<rect x="74" y="166" width="14" height="10" fill="#1B2028"/>')
        # whiteboard with a free-body sketch, a checklist and sticky notes (right)
        wb = ('<rect x="296" y="60" width="140" height="150" rx="4" fill="#8A939C"/><rect x="301" y="65" width="130" height="138" rx="2" fill="#FAFBFC"/>'
              '<text x="310" y="80" font-family="Inter" font-weight="800" font-size="8" fill="#2A3544" letter-spacing="1">ECR 214</text>'
              '<path d="M318 140 L318 100 L330 100 L330 128 L366 128 L366 140 Z" fill="none" stroke="#2A3544" stroke-width="2" stroke-linejoin="round"/>'
              '<path d="M308 104 L308 142 M304 108 L308 104 L312 108 M304 116 L308 112 M304 124 L308 120 M304 132 L308 128" stroke="#2A3544" stroke-width="1.4" fill="none"/>'
              '<path d="M360 100 L360 124 M355 117 L360 124 L365 117" stroke="#D8432F" stroke-width="2" fill="none" stroke-linecap="round"/>'
              '<path d="M314 154 L346 154 M340 150 L346 154 L340 158" stroke="#2E7DBA" stroke-width="2" fill="none" stroke-linecap="round"/>'
              + ''.join(f'<rect x="372" y="{y}" width="7" height="7" rx="1" fill="none" stroke="#2A3544" stroke-width="1.2"/><rect x="383" y="{y+2.5}" width="{w}" height="2.2" rx="1" fill="#6A7480"/>' for y, w in ((96, 34), (110, 28), (124, 36), (138, 24)))
              + '<path d="M373 99 L375.5 101.5 L379 97 M373 113 L375.5 115.5 L379 111" stroke="#3E9C5A" stroke-width="1.6" fill="none"/>'
              '<text x="310" y="180" font-family="Inter" font-weight="700" font-size="7" fill="#2E7DBA">HAND CALC FIRST</text>'
              '<rect x="392" y="160" width="32" height="32" fill="#FFE37A"/><rect x="397" y="168" width="22" height="2" fill="#8A7A30"/><rect x="397" y="174" width="16" height="2" fill="#8A7A30"/>'
              f'<rect x="402" y="132" width="20" height="20" fill="{a}" opacity="0.85" transform="rotate(-6 412 142)"/>'
              '<rect x="301" y="203" width="130" height="5" fill="#8A939C"/><rect x="330" y="199" width="16" height="5" rx="2" fill="#2E7DBA"/><rect x="350" y="199" width="16" height="5" rx="2" fill="#D8432F"/>')
        # pegboard tool strip with spanners above the bench (behind head area kept clear)
        peg = ('<rect x="10" y="186" width="120" height="44" rx="3" fill="#C7B596"/>'
               + ''.join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="#8E7D60"/>' for x in range(18, 128, 10) for y in (194, 206, 218))
               + ''.join(f'<path d="M{x} 196 L{x} 222" stroke="#8A939C" stroke-width="4" stroke-linecap="round"/><circle cx="{x}" cy="195" r="4.5" fill="none" stroke="#8A939C" stroke-width="3"/>' for x in (26, 42, 58))
               + f'<rect x="78" y="194" width="40" height="26" rx="3" fill="#2A3544"/><rect x="82" y="198" width="32" height="12" rx="2" fill="#B9E3C6"/><text x="98" y="207" font-family="Inter" font-weight="800" font-size="7" fill="#1E3A2A" text-anchor="middle">24.0</text>'
               f'<path d="M86 220 L86 232 M110 220 L110 232" stroke="{a}" stroke-width="2"/>')
        floor = '<rect x="0" y="236" width="440" height="56" fill="#9AA6AE" opacity="0.35"/>'
        # workbench: pump unit with a motor bracket, white hard hat, calipers, drawing print, mug
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#56616C"/><rect x="0" y="284" width="{PW}" height="10" fill="#7C8894"/><rect x="0" y="294" width="{PW}" height="4" fill="#3E4750"/>'
                # pump: base plate, motor, volute
                '<rect x="10" y="274" width="112" height="10" rx="2" fill="#3E4750"/>'
                '<rect x="16" y="234" width="56" height="38" rx="8" fill="#2E6FA6"/>' + ''.join(f'<path d="M{x} 236 L{x} 270" stroke="#245A88" stroke-width="2.5"/>' for x in range(24, 68, 7))
                + '<rect x="70" y="244" width="10" height="18" fill="#8A939C"/><circle cx="98" cy="253" r="20" fill="#2E6FA6"/><circle cx="98" cy="253" r="9" fill="#245A88"/><rect x="92" y="226" width="12" height="10" fill="#8A939C"/>'
                f'<path d="M22 272 L22 262 L32 262 L32 274" fill="none" stroke="{a}" stroke-width="3.5"/><path d="M58 272 L58 262 L68 262 L68 274" fill="none" stroke="{a}" stroke-width="3.5"/>'
                '<path d="M27 266 L30 270 L28 273" stroke="#D8432F" stroke-width="1.4" fill="none"/>'
                # drawing print with title block and calipers
                '<path d="M296 252 L370 249 L373 290 L299 292 Z" fill="#F4F6F8"/>'
                '<path d="M306 282 L306 260 L314 260 L314 274 L334 274 L334 282 Z" fill="none" stroke="#2E7DBA" stroke-width="1.5"/>'
                '<rect x="340" y="272" width="30" height="15" fill="none" stroke="#2A3544" stroke-width="1"/><text x="355" y="283" font-family="Inter" font-weight="800" font-size="6.5" fill="#2A3544" text-anchor="middle">REV C</text>'
                '<path d="M302 288 L360 266" stroke="#9AA3AC" stroke-width="4.5" stroke-linecap="round"/><path d="M355 262 L362 258 L366 269 Z" fill="#9AA3AC"/><rect x="320" y="275" width="15" height="9" rx="2" fill="#2A3544" transform="rotate(-20 327 279)"/>'
                # white hard hat on the bench
                '<path d="M380 284 Q380 250 406 248 Q432 250 432 284 Z" fill="#F7F7F2"/><path d="M374 284 L438 284 L438 290 L374 290 Z" fill="#E1E1DA"/><path d="M406 248 L406 284" stroke="#D2D2CA" stroke-width="5"/>'
                f'<rect x="386" y="264" width="11" height="7" rx="2" fill="{a}"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="170" r="160" fill="url(#g)"/>
        {top}{floor}{cad}{wb}{peg}{desk}'''
    if c["room"] == "store_aisle":
        a = c["accent"]; o = c["outfit"]
        # ceiling strip lights and a hanging aisle sign above the presenter
        top = (''.join(f'<rect x="{x}" y="0" width="70" height="6" rx="3" fill="#FFFFFF" opacity="0.9"/>' for x in (20, 186, 350))
               + '<path d="M176 0 L180 14 M264 0 L260 14" stroke="#5A616C" stroke-width="2"/>'
               + f'<rect x="150" y="14" width="140" height="34" rx="6" fill="{o}"/><rect x="154" y="18" width="132" height="26" rx="4" fill="none" stroke="#FFFFFF" stroke-width="1.5" opacity="0.55"/>'
               + '<text x="220" y="37" font-family="Inter" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle" letter-spacing="2">AISLE 7</text>')
        # tall gondola shelving with goods and shelf-edge labels (left)
        shelf = '<rect x="0" y="40" width="150" height="250" fill="#E6E2D8"/><rect x="146" y="40" width="8" height="250" fill="#B9B4A8"/>'
        rows = [(54, [("#2E7DBA", 22, 40, "box"), ("#2E7DBA", 22, 40, "box"), ("#F2B33D", 24, 34, "box"), ("#5BAA6A", 18, 40, "jar"), ("#5BAA6A", 18, 40, "jar")]),
                (128, [("#D8432F", 16, 38, "bottle"), ("#D8432F", 16, 38, "bottle"), ("#8E5BB5", 26, 30, "box"), ("#F7F4EE", 22, 36, "box"), ("#F7F4EE", 22, 36, "box")]),
                (202, [("#F28C5A", 20, 38, "jar"), ("#F28C5A", 20, 38, "jar"), ("#2B3550", 26, 36, "box"), ("#5BC0B0", 18, 32, "bottle"), ("#5BC0B0", 18, 32, "bottle")])]
        for y, items in rows:
            base = y + 46
            x = 8
            for col, w, h, kind in items:
                if kind == "box":
                    shelf += f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" rx="2" fill="{col}"/><rect x="{x+3}" y="{base-h+6}" width="{w-6}" height="7" rx="1.5" fill="#FFFFFF" opacity="0.75"/>'
                elif kind == "jar":
                    shelf += f'<rect x="{x}" y="{base-h+6}" width="{w}" height="{h-6}" rx="4" fill="{col}"/><rect x="{x+1}" y="{base-h}" width="{w-2}" height="7" rx="2" fill="#4A5260"/><rect x="{x+2}" y="{base-h+16}" width="{w-4}" height="10" fill="#FFFFFF" opacity="0.8"/>'
                else:
                    shelf += f'<path d="M{x+w/2-3} {base-h} L{x+w/2+3} {base-h} L{x+w/2+3} {base-h+8} Q{x+w} {base-h+12} {x+w} {base-h+20} L{x+w} {base} L{x} {base} L{x} {base-h+20} Q{x} {base-h+12} {x+w/2-3} {base-h+8} Z" fill="{col}"/><rect x="{x+2}" y="{base-14}" width="{w-4}" height="8" fill="#FFFFFF" opacity="0.8"/>'
                x += w + 6
            shelf += f'<rect x="0" y="{base}" width="148" height="10" fill="#C9C4B8"/>'
            shelf += ''.join(f'<rect x="{lx}" y="{base+2}" width="20" height="7" rx="1" fill="#FFF7D6"/><rect x="{lx+3}" y="{base+4}" width="11" height="1.6" fill="#4A5260"/><rect x="{lx+3}" y="{base+6.4}" width="7" height="1.4" fill="{a}"/>' for lx in (12, 62, 112))
        # end-cap display with a NEW IN header and stacked boxes (right)
        endcap = (f'<rect x="324" y="40" width="112" height="34" rx="5" fill="{a}"/>'
                  '<text x="380" y="63" font-family="Inter" font-weight="800" font-size="15" fill="#263452" text-anchor="middle" letter-spacing="2">NEW IN</text>'
                  '<rect x="328" y="74" width="104" height="216" fill="#ECE8DE"/><rect x="328" y="74" width="6" height="216" fill="#C9C4B8"/><rect x="426" y="74" width="6" height="216" fill="#C9C4B8"/>')
        for y in (150, 222):
            endcap += f'<rect x="328" y="{y}" width="104" height="8" fill="#C9C4B8"/>'
        # small kettles on top shelf, mugs on middle, boxed toasters bottom
        for i, x in enumerate((346, 380, 414)):
            endcap += (f'<path d="M{x-13} 148 L{x-10} 120 Q{x} 112 {x+10} 120 L{x+13} 148 Z" fill="{["#5BC0B0", "#D8432F", "#5BC0B0"][i]}"/>'
                       f'<path d="M{x+11} 126 Q{x+20} 128 {x+18} 140" stroke="#4A5260" stroke-width="3" fill="none"/><rect x="{x-4}" y="113" width="8" height="4" rx="2" fill="#4A5260"/>')
        for i, x in enumerate((342, 364, 386, 408)):
            endcap += f'<rect x="{x-8}" y="198" width="16" height="22" rx="3" fill="{["#F7F4EE", "#F2B33D", "#F7F4EE", "#F2B33D"][i]}"/><path d="M{x+8} 204 Q{x+15} 209 {x+8} 214" stroke="#B9B4A8" stroke-width="2.5" fill="none"/>'
        for x in (334, 384):
            endcap += f'<rect x="{x}" y="240" width="44" height="42" rx="2" fill="#C8955C"/><rect x="{x+6}" y="250" width="32" height="18" rx="2" fill="#FFFFFF" opacity="0.85"/><rect x="{x+11}" y="255" width="22" height="8" rx="3" fill="#8A929B"/>'
        floor = '<path d="M0 290 L440 290" stroke="#B9B4A8" stroke-width="2"/>'
        # service counter: tablet comparing two products, a shift-notes clipboard and a basket
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#A67C55"/><rect x="0" y="284" width="{PW}" height="10" fill="#C29A70"/><rect x="0" y="294" width="{PW}" height="4" fill="#7E5A3A"/>'
                '<rect x="14" y="226" width="104" height="62" rx="6" fill="#20242C"/><rect x="19" y="231" width="94" height="52" rx="2" fill="#F7F9FB"/>'
                '<text x="66" y="241" font-family="Inter" font-weight="800" font-size="7" fill="#263452" text-anchor="middle">COMPARE</text>'
                '<rect x="24" y="245" width="38" height="34" rx="3" fill="#E9EEF5"/><rect x="70" y="245" width="38" height="34" rx="3" fill="#E9EEF5"/>'
                '<path d="M35 262 L35 252 Q43 248 51 252 L51 262 Z" fill="#5BC0B0"/><path d="M81 262 L81 252 Q89 248 97 252 L97 262 Z" fill="#D8432F"/>'
                + ''.join(f'<path d="M{x} 270 L{x+3} 273 L{x+8} 267" stroke="#3E9C5A" stroke-width="2" fill="none" stroke-linecap="round"/><rect x="{x+11}" y="269" width="{w}" height="2.5" rx="1" fill="#8A929B"/>' for x, w in ((28, 18), (74, 14)))
                # clipboard with shift notes
                + '<rect x="330" y="230" width="58" height="60" rx="4" fill="#B9844C"/><rect x="335" y="238" width="48" height="48" fill="#FFFFFF"/><rect x="348" y="226" width="22" height="9" rx="3" fill="#8A929B"/>'
                '<text x="359" y="248" font-family="Inter" font-weight="800" font-size="6" fill="#263452" text-anchor="middle">SHIFT NOTES</text>'
                + ''.join(f'<rect x="340" y="{y}" width="5" height="5" rx="1" fill="none" stroke="#4A5260" stroke-width="1"/><rect x="348" y="{y+1.5}" width="{w}" height="2" rx="1" fill="#8A929B"/>' for y, w in ((254, 28), (263, 22), (272, 30)))
                + '<path d="M340 256 L342 258 L346 253 M340 265 L342 267 L346 262" stroke="#3E9C5A" stroke-width="1.6" fill="none"/>'
                # shopping basket
                + f'<path d="M394 252 L436 252 L430 288 L400 288 Z" fill="{o}"/><path d="M400 252 Q415 228 430 252" stroke="#4A5260" stroke-width="3.5" fill="none"/>'
                + ''.join(f'<path d="M{x} 258 L{x-1} 284" stroke="#FFFFFF" stroke-width="2" opacity="0.4"/>' for x in (404, 412, 420, 428))
                + '<rect x="402" y="244" width="12" height="12" rx="2" fill="#F2B33D"/><circle cx="422" cy="248" r="6" fill="#5BAA6A"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="170" r="160" fill="url(#g)"/>
        {top}{shelf}{endcap}{floor}{desk}'''
    if c["room"] == "branch_library":
        a = c["accent"]
        # arched window with trees outside
        win = ('<path d="M14 210 L14 86 Q14 24 82 24 Q150 24 150 86 L150 210 Z" fill="#6E4A32"/>'
               '<path d="M22 204 L22 88 Q22 32 82 32 Q142 32 142 88 L142 204 Z" fill="#CFE6F2"/>'
               '<ellipse cx="50" cy="176" rx="40" ry="34" fill="#7FAF7A"/><ellipse cx="112" cy="168" rx="36" ry="40" fill="#5E9A62"/><ellipse cx="80" cy="190" rx="50" ry="20" fill="#8DBE84"/>'
               '<rect x="104" y="180" width="6" height="24" fill="#6E4A32"/>'
               '<path d="M82 32 L82 204 M22 120 L142 120" stroke="#6E4A32" stroke-width="5"/>'
               '<path d="M36 60 L56 44 M30 82 L64 54" stroke="#FFFFFF" stroke-width="3" opacity="0.5" stroke-linecap="round"/>'
               '<rect x="8" y="206" width="148" height="10" rx="2" fill="#8A6244"/>')
        # hanging ASK US sign
        sign = (f'<path d="M184 0 L190 22 M256 0 L250 22" stroke="#3A3F48" stroke-width="2"/>'
                f'<rect x="168" y="20" width="104" height="34" rx="8" fill="{a}"/><rect x="172" y="24" width="96" height="26" rx="6" fill="none" stroke="#FFFFFF" stroke-width="1.5" opacity="0.6"/>'
                '<text x="220" y="43" font-family="Inter" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle" letter-spacing="2">ASK US</text>')
        # NEW THIS MONTH face-out display
        covers = [("#C8553D", "#F2C14E"), ("#2B3A5C", "#9FD3C7"), ("#F2C14E", "#2B3A5C"), ("#5E9A62", "#F5EFE3")]
        disp = ('<rect x="318" y="20" width="114" height="72" rx="4" fill="#8A6244"/><rect x="323" y="25" width="104" height="62" fill="#F5EFE3"/>'
                '<text x="375" y="39" font-family="Inter" font-weight="800" font-size="8.5" fill="#2B3A5C" text-anchor="middle" letter-spacing="1">NEW THIS MONTH</text>')
        for i, (bc, ic) in enumerate(covers):
            x = 328 + i * 25
            disp += (f'<rect x="{x}" y="48" width="21" height="30" rx="1.5" fill="{bc}"/><rect x="{x+4}" y="54" width="13" height="3" rx="1" fill="{ic}"/>'
                     f'<circle cx="{x+10.5}" cy="67" r="5" fill="{ic}" opacity="0.85"/>')
        disp += '<rect x="323" y="80" width="104" height="5" fill="#A87C58"/>'
        # card catalogue cabinet
        cab = '<rect x="330" y="128" width="100" height="134" rx="4" fill="#7A4E30"/><rect x="330" y="128" width="100" height="8" rx="3" fill="#94623E"/>'
        for r in range(4):
            for k in range(3):
                x, y = 336 + k * 31, 142 + r * 29
                cab += (f'<rect x="{x}" y="{y}" width="27" height="24" rx="2" fill="#A06A42"/><rect x="{x+7}" y="{y+4}" width="13" height="7" fill="#F5EFE3"/>'
                        f'<rect x="{x+9}" y="{y+6.5}" width="9" height="1.6" fill="#8A929B"/><path d="M{x+8} {y+17} Q{x+13.5} {y+21} {x+19} {y+17}" stroke="#E0B85A" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
        plant = ('<path d="M366 126 L370 106 L390 106 L394 126 Z" fill="#C8553D"/>'
                 '<path d="M380 106 Q368 98 358 100 Q368 102 378 106 M380 106 Q392 96 404 98 Q392 102 382 106 M380 106 Q380 100 384 96" stroke="#5E9A62" stroke-width="5" fill="none" stroke-linecap="round"/>')
        # desk: catalogue terminal, book stack, date stamp, returns slot
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#6E4A32"/><rect x="0" y="284" width="{PW}" height="10" fill="#8A6244"/><rect x="0" y="294" width="{PW}" height="4" fill="#553826"/>'
                '<rect x="20" y="214" width="98" height="64" rx="5" fill="#2B2F3A"/><rect x="25" y="219" width="88" height="50" rx="2" fill="#F5F7F4"/>'
                f'<rect x="25" y="219" width="88" height="9" fill="{a}"/><text x="29" y="226" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF">CATALOGUE</text>'
                '<rect x="29" y="232" width="62" height="9" rx="2" fill="#FFFFFF" stroke="#9AA6A4" stroke-width="1"/><rect x="93" y="232" width="16" height="9" rx="2" fill="#2B3A5C"/>'
                '<rect x="29" y="246" width="7" height="9" fill="#C8553D"/><rect x="40" y="247" width="40" height="2.5" rx="1" fill="#2B2F3A"/><rect x="40" y="252" width="28" height="2" rx="1" fill="#8A929B"/>'
                '<rect x="29" y="258" width="7" height="9" fill="#5E9A62"/><rect x="40" y="259" width="44" height="2.5" rx="1" fill="#2B2F3A"/><rect x="40" y="264" width="22" height="2" rx="1" fill="#8A929B"/>'
                '<rect x="62" y="278" width="14" height="8" fill="#2B2F3A"/><rect x="50" y="282" width="38" height="4" rx="2" fill="#2B2F3A"/>'
                '<rect x="124" y="272" width="12" height="14" rx="2" fill="#2B2F3A"/><rect x="120" y="268" width="20" height="5" rx="2" fill="#C8553D"/><path d="M130 268 L130 254" stroke="#3A3F48" stroke-width="5" stroke-linecap="round"/><circle cx="130" cy="252" r="5" fill="#3A3F48"/>'
                '<rect x="300" y="270" width="64" height="16" rx="2" fill="#2B3A5C"/><rect x="304" y="256" width="58" height="14" rx="2" fill="#F2C14E"/><rect x="298" y="244" width="62" height="12" rx="2" fill="#C8553D"/>'
                '<rect x="306" y="261" width="40" height="3" fill="#FFFFFF" opacity="0.45"/><rect x="302" y="248" width="30" height="3" fill="#FFFFFF" opacity="0.45"/>'
                '<rect x="372" y="300" width="56" height="20" rx="3" fill="#553826"/><rect x="380" y="306" width="40" height="5" rx="2" fill="#1E1A16"/>'
                '<text x="400" y="330" font-family="Inter" font-weight="800" font-size="7" fill="#E9DCC6" text-anchor="middle" letter-spacing="1">RETURNS</text>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{win}{sign}{disp}{plant}{cab}{desk}'''
    if c["room"] == "edit_suite":
        a = c["accent"]
        # acoustic foam panels, top band
        foam = ''.join(f'<rect x="{x}" y="{y}" width="34" height="34" rx="3" fill="#262A3C"/>' + ''.join(f'<path d="M{x+4} {y+6+k*8} Q{x+17} {y+2+k*8} {x+30} {y+6+k*8}" stroke="#30354A" stroke-width="3" fill="none"/>' for k in range(4))
                       for x in range(4, 440, 38) for y in (6, 44) if not (150 < x < 270))
        # left monitor: timeline with clip blocks, audio waveforms and a playhead
        tl = ('<rect x="6" y="88" width="158" height="112" rx="6" fill="#0A0B10"/><rect x="12" y="94" width="146" height="94" fill="#1A1D27"/>'
              '<text x="16" y="105" font-family="Inter" font-weight="800" font-size="7" fill="#8C93A8" letter-spacing="1">NORTHGATE_v3</text>'
              '<text x="154" y="105" font-family="Inter" font-weight="700" font-size="7" fill="#F2C14E" text-anchor="end">01:42:08</text>')
        for row, (y, clips) in enumerate([(112, [(14, 30, "#5B8DEF"), (46, 22, "#5B8DEF"), (70, 40, "#9B6BE0"), (112, 44, "#5B8DEF")]),
                                          (128, [(14, 52, "#3FB68B"), (68, 26, "#3FB68B"), (96, 58, "#3FB68B")]),
                                          (144, [(14, 140, "#2F8F6E")])]):
            for x, w, col in clips:
                tl += f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="2" fill="{col}"/>'
        tl += ''.join(f'<path d="M{x} {162 - (x*7)%9} L{x} {170 + (x*5)%7}" stroke="#7FD1AE" stroke-width="1.6"/>' for x in range(16, 154, 4))
        tl += ''.join(f'<rect x="{x}" y="178" width="{w}" height="6" rx="2" fill="#F2C14E" opacity="0.9"/>' for x, w in [(20, 24), (52, 30), (90, 22), (118, 32)])
        tl += f'<path d="M84 108 L84 188" stroke="{a}" stroke-width="2"/><path d="M79 106 L89 106 L84 112 Z" fill="{a}"/>'
        tl += '<rect x="76" y="200" width="18" height="14" fill="#14161F"/><rect x="58" y="212" width="54" height="5" rx="2" fill="#14161F"/>'
        # right monitor: viewer showing a bike wheel frame with safe-area guides
        vw = ('<rect x="278" y="88" width="156" height="104" rx="6" fill="#0A0B10"/><rect x="284" y="94" width="144" height="82" fill="#E9B872"/>'
              '<rect x="284" y="94" width="144" height="40" fill="#F4D49A"/>'
              '<rect x="284" y="150" width="144" height="26" fill="#6E4B34"/>'
              '<circle cx="330" cy="146" r="20" fill="none" stroke="#2A2D34" stroke-width="4"/><circle cx="388" cy="146" r="20" fill="none" stroke="#2A2D34" stroke-width="4"/>'
              + ''.join(f'<path d="M{cx} 146 L{cx+18*dx:.0f} {146+18*dy:.0f}" stroke="#2A2D34" stroke-width="1"/>' for cx in (330, 388) for dx, dy in [(1,0),(0.7,0.7),(0,1),(-0.7,0.7),(-1,0),(-0.7,-0.7),(0,-1),(0.7,-0.7)])
              + '<path d="M330 146 L352 124 L376 124 L388 146 M352 124 L360 146 L330 146 M376 124 L372 114 L380 114" stroke="#C0392B" stroke-width="4" fill="none" stroke-linejoin="round"/>'
              '<rect x="296" y="102" width="120" height="66" fill="none" stroke="#FFFFFF" stroke-width="1" stroke-dasharray="3 3" opacity="0.7"/>'
              '<rect x="314" y="160" width="84" height="10" rx="2" fill="#000000" opacity="0.55"/><rect x="320" y="164" width="72" height="2.5" rx="1" fill="#FFFFFF"/>'
              '<rect x="284" y="178" width="144" height="10" fill="#14161F"/><path d="M290 183 L420 183" stroke="#3A3F52" stroke-width="2"/><circle cx="342" cy="183" r="3.5" fill="#F28C28"/>'
              '<rect x="348" y="192" width="18" height="16" fill="#14161F"/><rect x="330" y="206" width="54" height="5" rx="2" fill="#14161F"/>')
        # bias light glow behind monitors
        glow = ('<ellipse cx="86" cy="150" rx="110" ry="80" fill="#5B6CFF" opacity="0.13"/><ellipse cx="356" cy="146" rx="110" ry="80" fill="#B05BFF" opacity="0.12"/>')
        # desk: keyboard, jog-wheel controller, speaker, sticky note, coffee
        desk = (f'<rect x="0" y="262" width="{PW}" height="378" fill="#2A2420"/><rect x="0" y="256" width="{PW}" height="10" fill="#3A322C"/>'
                '<rect x="18" y="220" width="40" height="40" rx="5" fill="#16171D"/><circle cx="38" cy="236" r="11" fill="#2C2E38"/><circle cx="38" cy="236" r="5" fill="#0E0F14"/><circle cx="38" cy="253" r="4" fill="#2C2E38"/>'
                '<rect x="66" y="240" width="74" height="20" rx="4" fill="#20222B"/><circle cx="122" cy="250" r="8" fill="#3A3D4A" stroke="#555A6B" stroke-width="1.5"/><circle cx="125" cy="247" r="1.6" fill="#AAB0C0"/>'
                + ''.join(f'<rect x="{x}" y="{y}" width="8" height="5" rx="1.2" fill="{col}"/>' for x, y, col in [(72, 244, "#C0392B"), (82, 244, "#3FB68B"), (92, 244, "#5B8DEF"), (72, 252, "#3A3D4A"), (82, 252, "#3A3D4A"), (92, 252, "#3A3D4A"), (102, 248, a)])
                + '<g transform="rotate(5 392 236)"><rect x="370" y="214" width="44" height="40" rx="1.5" fill="#F6D365"/>'
                '<text x="392" y="230" font-family="Inter" font-weight="800" font-size="7.5" fill="#3A3226" text-anchor="middle">CLIENT</text>'
                '<text x="392" y="242" font-family="Inter" font-weight="800" font-size="7.5" fill="#3A3226" text-anchor="middle">FRI 3PM</text></g>'
                '<rect x="330" y="232" width="24" height="28" rx="4" fill="#F4F1EA"/><path d="M354 238 Q364 240 362 250 Q360 256 354 254" stroke="#F4F1EA" stroke-width="4" fill="none"/>'
                f'<rect x="330" y="236" width="24" height="5" fill="{a}"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{foam}{glow}{tl}{vw}{desk}'''
    if c["room"] == "war_room":
        a = c["accent"]
        # glass whiteboard with a hand-drawn issue tree, left
        wb = ('<rect x="8" y="22" width="150" height="176" rx="4" fill="#F7FAFB" opacity="0.95"/><rect x="8" y="22" width="150" height="176" rx="4" fill="none" stroke="#8A97A3" stroke-width="3"/>'
              '<text x="83" y="40" font-family="Inter" font-weight="800" font-size="9" fill="#2B3440" text-anchor="middle" letter-spacing="1.2">WHY LATE?</text>'
              '<rect x="54" y="48" width="58" height="18" rx="3" fill="none" stroke="#2B3440" stroke-width="2"/><rect x="62" y="55" width="42" height="3" rx="1.5" fill="#2B3440"/>')
        mids = [(30, 96), (83, 96), (136, 96)]
        for x, y in mids:
            wb += f'<path d="M83 66 L83 76 L{x} 76 L{x} {y-8}" stroke="#2B3440" stroke-width="1.8" fill="none"/>'
            wb += f'<rect x="{x-22}" y="{y-8}" width="44" height="16" rx="3" fill="none" stroke="{"#C0392B" if x == 83 else "#2B3440"}" stroke-width="2"/><rect x="{x-14}" y="{y-2}" width="28" height="3" rx="1.5" fill="#5A6672"/>'
            for dx in (-12, 12):
                wb += f'<path d="M{x} {y+8} L{x} {y+18} L{x+dx} {y+18} L{x+dx} {y+26}" stroke="#5A6672" stroke-width="1.5" fill="none"/><rect x="{x+dx-9}" y="{y+26}" width="18" height="12" rx="2" fill="none" stroke="#5A6672" stroke-width="1.5"/>'
        wb += '<ellipse cx="83" cy="88" rx="30" ry="15" fill="none" stroke="#C0392B" stroke-width="2" transform="rotate(-4 83 88)" opacity="0.0"/>'
        for i, (x, y, col) in enumerate([(14, 152, "#F6D365"), (46, 158, "#9FE2BF"), (78, 150, "#F7A8B8"), (112, 156, "#9FC9F2")]):
            r = (-5, 3, -2, 4)[i]
            wb += (f'<g transform="rotate({r} {x+14} {y+14})"><rect x="{x}" y="{y}" width="28" height="28" rx="1.5" fill="{col}"/>'
                   f'<rect x="{x+5}" y="{y+8}" width="18" height="2.5" rx="1" fill="#3A3226" opacity="0.5"/><rect x="{x+5}" y="{y+15}" width="13" height="2.5" rx="1" fill="#3A3226" opacity="0.5"/></g>')
        # wall screen with a slide: action title bar and a bar chart, right
        scr = ('<rect x="300" y="20" width="132" height="92" rx="5" fill="#1E2630"/><rect x="306" y="26" width="120" height="76" fill="#FFFFFF"/>'
               f'<rect x="312" y="32" width="96" height="5" rx="2.5" fill="#1E2630"/><rect x="312" y="41" width="70" height="3" rx="1.5" fill="#9AA6B2"/>'
               '<path d="M314 94 L420 94" stroke="#9AA6B2" stroke-width="1.5"/>')
        for i, h in enumerate((22, 30, 16, 38, 44)):
            scr += f'<rect x="{318 + i*20}" y="{94-h}" width="13" height="{h}" fill="{a if i == 4 else "#7D8FA3"}"/>'
        scr += '<rect x="360" y="112" width="12" height="10" fill="#1E2630"/><rect x="346" y="120" width="40" height="5" rx="2.5" fill="#1E2630"/>'
        # printed deck pinned on the wall below the screen
        deck = ('<g transform="rotate(-3 366 170)"><rect x="330" y="138" width="78" height="56" rx="2" fill="#FFFFFF" stroke="#AEB9C4" stroke-width="1.5"/>'
                f'<rect x="336" y="144" width="66" height="4" rx="2" fill="#2B3440"/><rect x="336" y="154" width="30" height="30" rx="2" fill="#E8EEF2"/>'
                f'<path d="M340 178 L348 170 L354 174 L362 162" stroke="{a}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                '<rect x="370" y="156" width="28" height="3" rx="1.5" fill="#9AA6B2"/><rect x="370" y="164" width="24" height="3" rx="1.5" fill="#9AA6B2"/><rect x="370" y="172" width="26" height="3" rx="1.5" fill="#9AA6B2"/>'
                '<circle cx="369" cy="140" r="3.5" fill="#C0392B"/></g>')
        # pendant lights
        lamp = ''.join(f'<path d="M{x} 0 L{x} 14" stroke="#2B3440" stroke-width="2.5"/><path d="M{x-14} 28 Q{x-12} 14 {x} 14 Q{x+12} 14 {x+14} 28 Z" fill="#2B3440"/><ellipse cx="{x}" cy="28" rx="13" ry="3.5" fill="#FFE7A8"/>' for x in (200, 244))
        # window mullions behind (glass office wall)
        glass = ''.join(f'<path d="M{x} 0 L{x} 286" stroke="#FFFFFF" stroke-width="3" opacity="0.35"/>' for x in (170, 290))
        table = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#3E4A56"/><rect x="0" y="286" width="{PW}" height="8" fill="#56636F"/><rect x="0" y="294" width="{PW}" height="4" fill="#2A333C"/>'
                 # stack of printed decks and a pen, left
                 '<rect x="18" y="274" width="62" height="6" rx="1" fill="#FFFFFF"/><rect x="20" y="268" width="62" height="6" rx="1" fill="#EEF2F5"/><rect x="16" y="280" width="64" height="6" rx="1" fill="#FFFFFF"/>'
                 f'<rect x="22" y="262" width="58" height="6" rx="1" fill="#FFFFFF"/><rect x="22" y="262" width="58" height="2" fill="{a}"/>'
                 '<path d="M30 258 L76 250" stroke="#1E2630" stroke-width="3" stroke-linecap="round"/>'
                 # coffee cup and croissant on a napkin (the bakery client)
                 '<path d="M92 262 L96 288 L114 288 L118 262 Z" fill="#FFFFFF"/><rect x="90" y="258" width="30" height="6" rx="2" fill="#2E5A4C"/>'
                 '<rect x="360" y="282" width="62" height="6" rx="1" fill="#FFFFFF" opacity="0.9"/>'
                 '<path d="M366 282 Q370 262 391 260 Q412 262 416 282 Z" fill="#D99A4E"/><path d="M378 280 Q382 268 386 264 M392 280 Q393 268 394 262 M404 280 Q402 268 398 264" stroke="#A86A2C" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                 '<path d="M372 270 Q380 266 384 270" stroke="#F2C98C" stroke-width="2" fill="none" opacity="0.7"/>'
                 # laptop, right-centre
                 '<path d="M282 286 L290 250 L350 250 L344 286 Z" fill="#B8C0C8"/><path d="M286 282 L293 254 L346 254 L340 282 Z" fill="#1F2A3A"/>'
                 f'<rect x="298" y="260" width="34" height="4" rx="2" fill="{a}"/><rect x="297" y="268" width="26" height="3" rx="1.5" fill="#8A97A3"/><rect x="296" y="274" width="30" height="3" rx="1.5" fill="#8A97A3"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFF3C9" stop-opacity="0.35"/><stop offset="1" stop-color="#FFF3C9" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glass}<circle cx="222" cy="110" r="150" fill="url(#g)"/>
        {wb}{scr}{deck}{lamp}{table}'''
    if c["room"] == "event_venue":
        a = c["accent"]
        import math
        # string lights: two swags across the top, warm bulbs with glow
        lights = ''
        for (x0, x1, y0, sag) in [(-10, 220, 14, 34), (220, 450, 14, 36)]:
            lights += f'<path d="M{x0} {y0} Q{(x0+x1)/2} {y0+2*sag} {x1} {y0}" stroke="#141020" stroke-width="2" fill="none"/>'
            for i in range(1, 8):
                t = i / 8; x = (1-t)**2*x0 + 2*(1-t)*t*(x0+x1)/2 + t*t*x1; y = (1-t)**2*y0 + 2*(1-t)*t*(y0+2*sag) + t*t*y0
                lights += f'<circle cx="{x:.0f}" cy="{y+7:.0f}" r="11" fill="#FFD98A" opacity="0.18"/><rect x="{x-2.5:.0f}" y="{y:.0f}" width="5" height="4" fill="#3A3346"/><ellipse cx="{x:.0f}" cy="{y+8:.0f}" rx="4.5" ry="5.5" fill="#FFE3A3"/>'
        # welcome easel sign, left
        easel = ('<path d="M40 236 L58 150 M118 236 L100 150 M79 236 L79 160" stroke="#8A6A48" stroke-width="5" stroke-linecap="round"/>'
                 '<rect x="16" y="86" width="126" height="118" rx="6" fill="#F7F1E6" stroke="#C9A86A" stroke-width="4"/>'
                 '<text x="79" y="112" font-family="Inter" font-weight="800" font-size="11" fill="#5A4A3A" text-anchor="middle" letter-spacing="2">WELCOME</text>'
                 f'<path d="M36 120 L122 120" stroke="{a}" stroke-width="2"/>'
                 '<text x="79" y="142" font-family="Inter" font-weight="800" font-size="17" fill="#1E6B6B" text-anchor="middle">FERNHILL</text>'
                 '<text x="79" y="160" font-family="Inter" font-weight="600" font-size="10" fill="#5A4A3A" text-anchor="middle" letter-spacing="1.5">TEAM OFFSITE</text>'
                 '<path d="M50 176 Q60 168 70 176 Q79 168 88 176 Q98 168 108 176" stroke="#7FA88A" stroke-width="2.5" fill="none"/>'
                 '<text x="79" y="194" font-family="Inter" font-weight="600" font-size="9" fill="#8A7A6A" text-anchor="middle">DAY 1 · 09:00</text>')
        # tall window onto the lake, right
        win = ('<rect x="318" y="76" width="114" height="160" rx="6" fill="#2A2238"/>'
               '<rect x="326" y="84" width="98" height="144" fill="#F4B98A"/><rect x="326" y="84" width="98" height="60" fill="#E9906E" opacity="0.55"/>'
               '<circle cx="392" cy="150" r="14" fill="#FFE1A6"/>'
               '<path d="M326 160 L350 136 L370 152 L394 128 L424 156 L424 168 L326 168 Z" fill="#6E5A7A"/>'
               '<rect x="326" y="166" width="98" height="62" fill="#4E6E8E"/><path d="M380 172 L404 172 M372 184 L412 184 M386 196 L400 196" stroke="#FFE1A6" stroke-width="2.5" opacity="0.8"/>'
               + ''.join(f'<path d="M{x} {y} L{x-9} {y+26} L{x+9} {y+26} Z" fill="#2E4A3A"/><path d="M{x} {y+8} L{x-11} {y+36} L{x+11} {y+36} Z" fill="#2E4A3A"/>' for x, y in [(336, 168), (352, 178)])
               + '<path d="M375 84 L375 228 M326 156 L424 156" stroke="#2A2238" stroke-width="5"/>'
               '<path d="M318 236 L432 236" stroke="#1A1424" stroke-width="6"/>')
        # registration table with white cloth, badges, a walkie-talkie and a table-number card
        table = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#EDE8F0"/><rect x="0" y="286" width="{PW}" height="10" fill="#FFFFFF"/>'
                 + ''.join(f'<path d="M{x} 300 L{x} 640" stroke="#D6CEDD" stroke-width="3"/>' for x in range(20, 440, 40))
                 + f'<rect x="0" y="296" width="{PW}" height="6" fill="{a}" opacity="0.85"/>'
                 # name badges laid out in rows, left
                 + ''.join(f'<rect x="{x}" y="{y}" width="26" height="18" rx="2" fill="#FFFFFF" stroke="#B9AFC6" stroke-width="1.5"/><rect x="{x}" y="{y}" width="26" height="5" rx="1" fill="{col}"/><rect x="{x+4}" y="{y+9}" width="16" height="2.5" rx="1" fill="#6A6276"/>'
                         for (x, y, col) in [(10, 250, "#1E6B6B"), (40, 250, a), (70, 250, "#1E6B6B"), (10, 268, a), (40, 268, "#1E6B6B"), (70, 268, a)])
                 # walkie-talkie
                 + '<rect x="354" y="236" width="24" height="50" rx="5" fill="#2B2F3A"/><rect x="370" y="216" width="5" height="24" rx="2" fill="#2B2F3A"/>'
                 '<rect x="358" y="244" width="16" height="12" rx="2" fill="#9FE2BF"/>' + ''.join(f'<path d="M359 {y} L373 {y}" stroke="#555B68" stroke-width="2"/>' for y in (264, 270, 276))
                 # table number tent card
                 + '<path d="M392 286 L404 246 L428 246 L436 286 Z" fill="#FFFFFF" stroke="#C9A86A" stroke-width="2"/>'
                 '<text x="416" y="276" font-family="Inter" font-weight="800" font-size="20" fill="#1E6B6B" text-anchor="middle">7</text>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFD98A" stop-opacity="0.25"/><stop offset="1" stop-color="#FFD98A" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="120" r="170" fill="url(#g)"/>
        {lights}{easel}{win}{table}'''
    if c["room"] == "product_lab":
        a = c["accent"]
        # customer journey map on the left wall: five stages, a feelings line with faces, sticky notes
        jm = ('<rect x="8" y="24" width="142" height="144" rx="6" fill="#FBFAF6"/><rect x="8" y="24" width="142" height="144" rx="6" fill="none" stroke="#8E9C90" stroke-width="3"/>'
              f'<rect x="8" y="24" width="142" height="20" rx="6" fill="{a}"/><rect x="8" y="36" width="142" height="8" fill="{a}"/>'
              '<text x="79" y="38" font-family="Inter" font-weight="800" font-size="9.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">JOURNEY MAP</text>'
              + ''.join(f'<path d="M{x} 52 L{x} 162" stroke="#E2DED4" stroke-width="1.5"/>' for x in (36, 64, 92, 120)))
        pts = [(22, 94), (50, 76), (78, 112), (106, 86), (134, 66)]
        jm += '<path d="M' + ' L'.join(f'{x} {y}' for x, y in pts) + '" stroke="#8E9C90" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/>'
        for i, (x, y) in enumerate(pts):
            sad = i == 2
            jm += (f'<circle cx="{x}" cy="{y}" r="9" fill="{"#F7A8B8" if sad else "#F6D365"}" stroke="#4A3E2A" stroke-width="1.5"/>'
                   f'<circle cx="{x-3}" cy="{y-2}" r="1.4" fill="#4A3E2A"/><circle cx="{x+3}" cy="{y-2}" r="1.4" fill="#4A3E2A"/>'
                   + (f'<path d="M{x-4} {y+5} Q{x} {y+1} {x+4} {y+5}" stroke="#4A3E2A" stroke-width="1.5" fill="none"/>' if sad else f'<path d="M{x-4} {y+2} Q{x} {y+6} {x+4} {y+2}" stroke="#4A3E2A" stroke-width="1.5" fill="none"/>'))
            jm += f'<rect x="{x-10}" y="54" width="20" height="6" rx="3" fill="#C9D3CB"/>'
        for i, (x, y, col) in enumerate([(12, 130, "#F6D365"), (40, 136, "#9FE2BF"), (68, 128, "#F7A8B8"), (96, 136, "#9FC9F2"), (124, 130, "#F6D365")]):
            r = (-4, 3, -2, 4, -3)[i]
            jm += (f'<g transform="rotate({r} {x+11} {y+11})"><rect x="{x}" y="{y}" width="22" height="22" rx="1.5" fill="{col}"/>'
                   f'<rect x="{x+4}" y="{y+6}" width="14" height="2.5" rx="1" fill="#4A3E2A" opacity="0.5"/><rect x="{x+4}" y="{y+12}" width="10" height="2.5" rx="1" fill="#4A3E2A" opacity="0.5"/></g>')
        # lit WHY? sign, top right
        sign = ('<rect x="326" y="24" width="104" height="54" rx="10" fill="#1F2A3A"/>'
                f'<text x="378" y="62" font-family="Inter" font-weight="800" font-size="30" fill="none" stroke="{a}" stroke-width="5" opacity="0.35" text-anchor="middle">WHY?</text>'
                '<text x="378" y="62" font-family="Inter" font-weight="800" font-size="30" fill="#F2C14E" text-anchor="middle">WHY?</text>'
                '<path d="M350 24 L346 8 M406 24 L410 8" stroke="#1F2A3A" stroke-width="2"/>')
        # persona card pinned below it
        card = ('<g transform="rotate(2 378 148)"><rect x="328" y="92" width="102" height="112" rx="5" fill="#FFFFFF" stroke="#9AA79B" stroke-width="2"/>'
                f'<rect x="328" y="92" width="102" height="18" rx="5" fill="#E5684C"/><rect x="328" y="104" width="102" height="6" fill="#E5684C"/>'
                '<text x="379" y="105" font-family="Inter" font-weight="800" font-size="9" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">PERSONA</text>'
                '<circle cx="352" cy="134" r="15" fill="#F6E3CF"/><circle cx="352" cy="130" r="6" fill="#8A5A3C"/><path d="M341 145 Q352 133 363 145 Z" fill="#8A5A3C"/>'
                '<rect x="373" y="122" width="48" height="5" rx="2.5" fill="#2B2F3A"/><rect x="373" y="132" width="38" height="3" rx="1.5" fill="#9AA6A4"/><rect x="373" y="139" width="44" height="3" rx="1.5" fill="#9AA6A4"/>'
                '<rect x="338" y="158" width="82" height="3" rx="1.5" fill="#9AA6A4"/><rect x="338" y="166" width="70" height="3" rx="1.5" fill="#9AA6A4"/>'
                f'<rect x="338" y="178" width="30" height="12" rx="6" fill="{a}" opacity="0.85"/><rect x="372" y="178" width="38" height="12" rx="6" fill="#9FE2BF"/>'
                '<circle cx="379" cy="94" r="4" fill="#E5684C" stroke="#8E2F1F" stroke-width="1"/></g>')
        lamp = '<path d="M232 0 L232 22" stroke="#1F2A3A" stroke-width="3"/><path d="M214 42 Q216 22 232 22 Q248 22 250 42 Z" fill="#2F6F5A"/><ellipse cx="232" cy="42" rx="18" ry="4" fill="#FFE7A8"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#C7AE8A"/><rect x="0" y="286" width="{PW}" height="8" fill="#DCC6A2"/><rect x="0" y="294" width="{PW}" height="4" fill="#9C8462"/>'
                # laptop with a rising usage chart, right
                '<path d="M330 286 L340 244 L422 244 L414 286 Z" fill="#B8C0C8"/><path d="M335 282 L344 248 L417 248 L409 282 Z" fill="#1F2A3A"/>'
                f'<path d="M348 274 L362 268 L374 271 L388 260 L404 254" stroke="{a}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                '<path d="M348 276 L404 276" stroke="#5A6578" stroke-width="1.5"/><circle cx="404" cy="254" r="3" fill="#F2C14E"/>'
                '<rect x="322" y="284" width="100" height="6" rx="3" fill="#D3D9DE"/>'
                # sticky-note pads and a marker, left
                '<rect x="18" y="268" width="34" height="18" rx="2" fill="#F6D365"/><rect x="18" y="264" width="34" height="6" fill="#E9C24F"/>'
                '<rect x="20" y="256" width="30" height="10" rx="2" fill="#F7A8B8" transform="rotate(-6 35 261)"/>'
                
                # mug
                '<rect x="64" y="252" width="26" height="34" rx="5" fill="#FFFFFF"/><path d="M90 260 Q104 262 102 272 Q100 280 90 278" stroke="#FFFFFF" stroke-width="5" fill="none"/>'
                f'<text x="77" y="276" font-family="Inter" font-weight="800" font-size="16" fill="{a}" text-anchor="middle">?</text>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFF3C9" stop-opacity="0.4"/><stop offset="1" stop-color="#FFF3C9" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="96" r="150" fill="url(#g)"/>
        {jm}{sign}{card}{lamp}{desk}'''
    if c["room"] == "lobby":
        import math
        a = c["accent"]
        # panelled lower wall
        wall = ('<rect x="0" y="200" width="440" height="92" fill="#8FA19E"/>'
                + ''.join(f'<path d="M{x} 200 L{x} 292" stroke="#7B8D8A" stroke-width="2"/>' for x in range(36, 440, 52))
                + '<rect x="0" y="196" width="440" height="6" fill="#6E807D"/>')
        # tall window onto a city skyline, left
        win = '<rect x="8" y="16" width="118" height="180" rx="3" fill="#3C4A5C"/><rect x="14" y="22" width="106" height="168" fill="#BFDDEE"/>'
        win += '<rect x="14" y="120" width="106" height="70" fill="#D9ECF5"/>'
        for x, w, h, col in [(16, 20, 92, "#7C93AE"), (38, 16, 64, "#93A9C2"), (56, 24, 112, "#6C83A0"), (82, 14, 76, "#8AA1BB"), (98, 20, 100, "#7890AB")]:
            win += f'<rect x="{x}" y="{190-h}" width="{w}" height="{h}" fill="{col}"/>'
            win += ''.join(f'<rect x="{x+3+j*6}" y="{194-h+i*10}" width="3" height="5" fill="#E8F2F8" opacity="0.8"/>' for i in range(h//10 - 1) for j in range(max(1, (w-4)//6)))
        win += '<path d="M67 22 L67 190 M14 106 L120 106" stroke="#3C4A5C" stroke-width="4"/>'
        # plant on the floor beside the window
        plant = ('<path d="M18 288 L24 250 L58 250 L64 288 Z" fill="#E8E2D6"/><rect x="20" y="246" width="42" height="7" rx="2" fill="#D3CBBB"/>'
                 + ''.join(f'<path d="M41 248 Q{41+dx} {200+abs(dx)//2} {41+dx*1.4:.0f} {178+abs(dx)}" stroke="#3E7D5A" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx in (-22, -10, 0, 12, 24)))
        # wall clock, top right of centre
        clock = ('<circle cx="370" cy="40" r="24" fill="#FFFFFF" stroke="#2B2F3A" stroke-width="4"/>'
                 + ''.join(f'<path d="M{370+17*math.cos(t*0.5236):.1f} {40+17*math.sin(t*0.5236):.1f} L{370+21*math.cos(t*0.5236):.1f} {40+21*math.sin(t*0.5236):.1f}" stroke="#2B2F3A" stroke-width="2"/>' for t in range(12))
                 + f'<path d="M370 40 L370 24 M370 40 L360 34" stroke="#2B2F3A" stroke-width="3" stroke-linecap="round"/><circle cx="370" cy="40" r="2.5" fill="{a}"/>')
        # countdown calendar with crossed-off days and the interview day circled, right
        cal = (f'<rect x="330" y="78" width="100" height="104" rx="4" fill="#FFFFFF" stroke="#9AA6A4" stroke-width="2"/><rect x="330" y="78" width="100" height="20" rx="4" fill="{a}"/>'
               '<text x="380" y="93" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle">THIS WEEK</text>')
        for i in range(12):
            x = 340 + (i % 4) * 22; y = 106 + (i // 4) * 24
            cal += f'<rect x="{x}" y="{y}" width="16" height="16" rx="2" fill="#EEF2F1"/>'
            if i < 6:
                cal += f'<path d="M{x+3} {y+3} L{x+13} {y+13} M{x+13} {y+3} L{x+3} {y+13}" stroke="#7B8D8A" stroke-width="2" stroke-linecap="round"/>'
        cal += f'<circle cx="{340+2*22+8}" cy="{106+24+8}" r="11" fill="none" stroke="{a}" stroke-width="3"/>'
        cal += f'<text x="380" y="178" font-family="Inter" font-weight="800" font-size="7.5" fill="{a}" text-anchor="middle">INTERVIEW</text>'
        # welcome sign above the lower wall, right
        sign = ('<rect x="330" y="200" width="100" height="26" rx="3" fill="#2B2F3A"/>'
                '<circle cx="346" cy="213" r="7" fill="none" stroke="#E7ECEA" stroke-width="2.5"/><path d="M342 213 L346 217 L351 209" stroke="#E7ECEA" stroke-width="2" fill="none" stroke-linecap="round"/>'
                '<text x="392" y="217" font-family="Inter" font-weight="700" font-size="10" fill="#E7ECEA" text-anchor="middle">WELCOME</text>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#5C4A3D"/><rect x="0" y="286" width="{PW}" height="8" fill="#7A6455"/><rect x="0" y="294" width="{PW}" height="4" fill="#3E3129"/>'
                # coffee cup, left
                '<path d="M82 262 L86 288 L104 288 L108 262 Z" fill="#FFFFFF"/><rect x="80" y="258" width="30" height="6" rx="2" fill="#2B2F3A"/><rect x="84" y="270" width="22" height="8" fill="#B8A27A"/>'
                # portfolio with CV and a printed question list, right
                '<rect x="332" y="246" width="98" height="42" rx="3" fill="#2B2F3A"/><rect x="340" y="238" width="58" height="48" fill="#FFFFFF" transform="rotate(-6 369 262)"/>'
                + ''.join(f'<rect x="{346}" y="{248 + i*7}" width="{40 - (i % 3) * 8}" height="3" fill="#9AA6A4" transform="rotate(-6 369 262)"/>' for i in range(5))
                + f'<text x="352" y="246" font-family="Inter" font-weight="800" font-size="7" fill="{a}" transform="rotate(-6 369 262)">CV</text>'
                '<rect x="398" y="252" width="26" height="34" rx="2" fill="#F6E7A8"/><path d="M402 260 L420 260 M402 266 L418 266 M402 272 L420 272" stroke="#8A7A40" stroke-width="2"/>'
                '<text x="404" y="282" font-family="Inter" font-weight="800" font-size="7" fill="#8A7A40">Q&amp;A</text>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="150" r="170" fill="url(#g)"/>
        {wall}{win}{plant}{clock}{cal}{sign}{desk}'''
    if c["room"] == "loading_dock":
        a = c["accent"]
        # corrugated warehouse wall and a hazard-striped kick rail
        wall = (''.join(f'<path d="M{x} 0 L{x} 286" stroke="#FFFFFF" stroke-width="3" opacity="0.06"/><path d="M{x+6} 0 L{x+6} 286" stroke="#000000" stroke-width="2" opacity="0.08"/>' for x in range(0, 440, 16))
                + '<rect x="0" y="262" width="440" height="24" fill="#2B2F36"/>'
                + '<defs><clipPath id="hz"><rect x="0" y="266" width="440" height="16"/></clipPath></defs><g clip-path="url(#hz)">'
                + ''.join(f'<path d="M{x} 282 L{x+12} 266 L{x+24} 266 L{x+12} 282 Z" fill="#F2C230"/>' for x in range(-20, 460, 24)) + '</g>')
        # roll-up dock door, half open, a delivery van backed up to it (left)
        door = ('<rect x="6" y="34" width="124" height="174" fill="#2B2F36"/>'
                '<rect x="14" y="42" width="108" height="166" fill="#D6E9F2"/><rect x="14" y="150" width="108" height="58" fill="#9AA6B2"/>'
                # van rear
                '<rect x="20" y="104" width="96" height="100" rx="6" fill="#F4F6F8"/><path d="M68 108 L68 200" stroke="#B9C2CC" stroke-width="2"/>'
                '<rect x="28" y="114" width="32" height="26" rx="3" fill="#5B6B7C"/><rect x="76" y="114" width="32" height="26" rx="3" fill="#5B6B7C"/>'
                '<rect x="22" y="170" width="8" height="18" rx="2" fill="#E0503A"/><rect x="106" y="170" width="8" height="18" rx="2" fill="#E0503A"/>'
                f'<rect x="40" y="150" width="56" height="10" rx="2" fill="{a}"/>'
                # shutter slats
                + '<rect x="14" y="42" width="108" height="62" fill="#AEB7C1"/>'
                + ''.join(f'<path d="M14 {y} L122 {y}" stroke="#7F8994" stroke-width="2"/>' for y in range(50, 104, 8))
                + '<rect x="14" y="100" width="108" height="6" fill="#5B6570"/><rect x="58" y="104" width="20" height="6" rx="2" fill="#2B2F36"/>'
                # dock sign
                f'<rect x="38" y="10" width="60" height="20" rx="3" fill="{a}"/><text x="68" y="25" font-family="Inter" font-weight="800" font-size="13" fill="#1A1D24" text-anchor="middle">DOCK 4</text>')
        # pallet racking with parcels (right)
        rack = ('<rect x="330" y="14" width="8" height="250" fill="#2E5FA8"/><rect x="424" y="14" width="8" height="250" fill="#2E5FA8"/>'
                f'<rect x="330" y="96" width="102" height="8" fill="{a}"/><rect x="330" y="182" width="102" height="8" fill="{a}"/>')
        for x, y, w, h, col in [(342, 54, 36, 42, "#C8955C"), (380, 64, 40, 32, "#B9844C"), (340, 140, 44, 42, "#B9844C"), (386, 150, 34, 32, "#D2A46C"),
                                (344, 226, 30, 36, "#C8955C"), (378, 236, 44, 26, "#B9844C")]:
            rack += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><rect x="{x + w//2 - 3}" y="{y}" width="6" height="{h}" fill="#E8D3A8" opacity="0.7"/>'
                     f'<rect x="{x+4}" y="{y+h-14}" width="14" height="10" fill="#FFFFFF"/>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#3A3F48"/><rect x="0" y="286" width="{PW}" height="8" fill="#5A616C"/><rect x="0" y="294" width="{PW}" height="4" fill="#23272E"/>'
                # parcels on the bench, left
                '<rect x="12" y="232" width="62" height="56" fill="#C8955C"/><rect x="40" y="232" width="8" height="56" fill="#E8D3A8" opacity="0.75"/>'
                '<rect x="16" y="252" width="22" height="26" fill="#FFFFFF"/>'
                + ''.join(f'<rect x="{18 + i*3}" y="266" width="{1 + (i % 2)}" height="10" fill="#1A1D24"/>' for i in range(6))
                + '<rect x="19" y="256" width="16" height="3" fill="#5B6570"/><rect x="19" y="261" width="12" height="2" fill="#5B6570"/>'
                '<rect x="76" y="252" width="38" height="36" fill="#B9844C"/><rect x="92" y="252" width="6" height="36" fill="#E8D3A8" opacity="0.75"/>'
                # tablet with a route map, right
                '<rect x="334" y="232" width="96" height="58" rx="6" fill="#1A1D24"/><rect x="339" y="237" width="86" height="48" rx="2" fill="#E9F0E4"/>'
                '<path d="M339 262 L425 254 M372 237 L366 285 M400 237 L408 285" stroke="#FFFFFF" stroke-width="4"/>'
                f'<path d="M348 276 L362 258 L384 266 L398 246 L416 250" stroke="{a}" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#2E5FA8" stroke="#FFFFFF" stroke-width="1.5"/>' for x, y in [(348, 276), (362, 258), (384, 266), (398, 246), (416, 250)]))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.35"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="150" r="170" fill="url(#g)"/>
        {wall}{door}{rack}{desk}'''
    if c["room"] == "gym_studio":
        a = c["accent"]
        # wall: lower rubber-panel wainscot and a wide mirror strip
        wall = ('<rect x="0" y="196" width="440" height="96" fill="#3A4150"/>'
                + ''.join(f'<path d="M{x} 196 L{x} 292" stroke="#2C323E" stroke-width="2"/>' for x in range(40, 440, 60))
                + f'<rect x="0" y="190" width="440" height="7" fill="{a}"/>')
        # whiteboard with the week's sessions, top left
        board = ('<rect x="12" y="20" width="114" height="112" rx="4" fill="#FFFFFF" stroke="#9AA4B0" stroke-width="3"/>'
                 '<text x="69" y="38" font-family="Inter" font-weight="800" font-size="10" fill="#1A3E92" text-anchor="middle">THIS WEEK</text>'
                 '<path d="M22 44 L116 44" stroke="#C9D0D8" stroke-width="1.5"/>')
        for i, (d, col, w) in enumerate([("MON", "#2350B8", 52), ("TUE", "#E0503A", 38), ("WED", "#2350B8", 58), ("THU", "#3E9C5A", 44), ("FRI", "#E0503A", 50)]):
            y = 54 + i * 15
            board += (f'<text x="22" y="{y+7}" font-family="Inter" font-weight="700" font-size="7.5" fill="#4A5260">{d}</text>'
                      f'<rect x="46" y="{y}" width="{w}" height="7" rx="3.5" fill="{col}" opacity="0.8"/>')
        board += '<path d="M104 118 L110 124 L120 110" stroke="#3E9C5A" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="18" y="132" width="102" height="6" rx="2" fill="#9AA4B0"/><rect x="30" y="130" width="14" height="4" rx="2" fill="#E0503A"/>'
        # wall clock, top centre-right
        clock = ('<circle cx="356" cy="40" r="22" fill="#FFFFFF" stroke="#2B2F3A" stroke-width="4"/>'
                 + ''.join(f'<path d="M{356+16*__import__("math").cos(t*0.5236):.1f} {40+16*__import__("math").sin(t*0.5236):.1f} L{356+19*__import__("math").cos(t*0.5236):.1f} {40+19*__import__("math").sin(t*0.5236):.1f}" stroke="#2B2F3A" stroke-width="2"/>' for t in range(12))
                 + '<path d="M356 40 L356 27 M356 40 L366 45" stroke="#2B2F3A" stroke-width="3" stroke-linecap="round"/><circle cx="356" cy="40" r="2.5" fill="#E0503A"/>')
        # resistance bands on hooks, right
        bands = '<rect x="332" y="78" width="96" height="7" rx="3" fill="#8A929B"/>'
        for x, col in [(346, "#E0503A"), (370, "#F2B63D"), (394, "#2350B8"), (416, "#3E9C5A")]:
            bands += f'<circle cx="{x}" cy="88" r="3" fill="#4A5260"/><path d="M{x-6} 90 Q{x-9} 130 {x} 150 Q{x+9} 130 {x+6} 90" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        # dumbbell rack, right on the wainscot
        rack = '<rect x="330" y="232" width="104" height="6" rx="2" fill="#20242C"/>'
        for i, (x, r, col) in enumerate([(346, 9, "#E0503A"), (372, 10, "#F2B63D"), (400, 11, "#2350B8")]):
            rack += (f'<rect x="{x-4}" y="{224-r}" width="8" height="{2*r}" rx="2" fill="{col}"/><rect x="{x+16}" y="{224-r}" width="8" height="{2*r}" rx="2" fill="{col}"/>'
                     f'<rect x="{x+4}" y="221" width="12" height="6" rx="2" fill="#8A929B"/>')
        # kettlebells, left on the wainscot
        kb = ''
        for x, r, col in [(68, 15, "#2B2F3A"), (102, 12, "#E0503A")]:
            kb += (f'<path d="M{x-r*0.6:.0f} {286-2*r:.0f} Q{x} {286-3.3*r:.0f} {x+r*0.6:.0f} {286-2*r:.0f}" stroke="{col}" stroke-width="5" fill="none"/>'
                   f'<circle cx="{x}" cy="{286-r}" r="{r}" fill="{col}"/><circle cx="{x-r*0.35:.0f}" cy="{286-r*1.3:.0f}" r="{r*0.25:.0f}" fill="#FFFFFF" opacity="0.25"/>')
        # plant, upper left beside the board
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#2B2F3A"/><rect x="0" y="286" width="{PW}" height="8" fill="#4A5260"/><rect x="0" y="294" width="{PW}" height="4" fill="#1A1D24"/>'
                # water bottle and a folded towel, left
                f'<rect x="20" y="226" width="26" height="62" rx="8" fill="#5BC0EB" opacity="0.9"/><rect x="24" y="214" width="18" height="14" rx="4" fill="#20242C"/><rect x="20" y="246" width="26" height="10" fill="#FFFFFF" opacity="0.35"/>'
                # tablet with a booking calendar, right
                '<rect x="334" y="236" width="94" height="54" rx="6" fill="#20242C"/><rect x="339" y="241" width="84" height="44" rx="2" fill="#F4F7FA"/><rect x="339" y="241" width="84" height="8" fill="#2350B8"/>'
                + ''.join(f'<rect x="{343 + j*16}" y="{253 + i*10}" width="12" height="7" rx="1.5" fill="{["#DCE4F2", "#C6F24E", "#DCE4F2", "#F6C9A0", "#DCE4F2"][(i*2+j) % 5]}"/>' for i in range(3) for j in range(5))
                )
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="220" cy="150" r="170" fill="url(#g)"/>
        {wall}{board}{clock}{bands}{rack}{kb}{desk}'''
    if c["room"] == "farm_office":
        a = c["accent"]
        planks = ''.join(f'<path d="M0 {y} L{PW} {y}" stroke="#7E5532" stroke-width="2" opacity="0.45"/>' for y in range(26, 292, 26))
        planks += ''.join(f'<path d="M{x} {y} L{x} {y+26}" stroke="#7E5532" stroke-width="2" opacity="0.35"/>' for i, y in enumerate(range(0, 286, 26)) for x in ([60, 210, 360] if i % 2 else [130, 290, 420]))
        # window over the fields with a red barn and a small tractor, top left
        win = ('<rect x="10" y="16" width="112" height="132" rx="4" fill="#F4ECDD"/><rect x="17" y="23" width="98" height="118" fill="#BFE0F2"/>'
               '<circle cx="98" cy="40" r="9" fill="#FCE7A2"/>'
               '<path d="M17 92 Q50 76 80 86 Q100 80 115 84 L115 141 L17 141 Z" fill="#8DBF6E"/><path d="M17 104 Q60 92 115 100 L115 141 L17 141 Z" fill="#C9B062"/>'
               + ''.join(f'<path d="M{x} 141 L{66 + (x-66)*0.35:.0f} 104" stroke="#A58E45" stroke-width="2"/>' for x in range(14, 124, 12))
               + '<rect x="30" y="72" width="26" height="20" fill="#B83A2E"/><path d="M27 73 L43 60 L59 73 Z" fill="#8E2A22"/><rect x="38" y="80" width="10" height="12" fill="#F4ECDD"/><path d="M38 80 L48 92 M48 80 L38 92" stroke="#B83A2E" stroke-width="1.5"/>'
               '<rect x="60" y="68" width="8" height="24" rx="3" fill="#D9D3C6"/><path d="M60 68 Q64 62 68 68 Z" fill="#9A9488"/>'
               '<g transform="translate(84 86)"><rect x="0" y="0" width="16" height="9" rx="1.5" fill="#3E7A3A"/><rect x="9" y="-7" width="8" height="8" fill="#3E7A3A"/><rect x="10.5" y="-5.5" width="5" height="5" fill="#BFE0F2"/>'
               '<circle cx="4" cy="10" r="4" fill="#2B2F3A"/><circle cx="14" cy="9" r="6" fill="#2B2F3A"/><circle cx="14" cy="9" r="2" fill="#F2C14E"/></g>'
               '<path d="M66 23 L66 141 M17 82 L115 82" stroke="#F4ECDD" stroke-width="4"/>')
        # season planner calendar, top right
        cal = ('<rect x="324" y="18" width="104" height="108" rx="5" fill="#FBF6EA" stroke="#D8C8A8" stroke-width="2"/><rect x="324" y="18" width="104" height="18" rx="5" fill="#3E6B3A"/>'
               '<text x="376" y="31" font-family="Inter" font-weight="800" font-size="9" fill="#FFFFFF" text-anchor="middle">FARM YEAR</text>'
               '<circle cx="350" cy="16" r="3" fill="#7E5532"/><circle cx="402" cy="16" r="3" fill="#7E5532"/>')
        for i, (lab, col) in enumerate([("WINTER", "#CFE3F2"), ("SPRING", "#CDE8C2"), ("SUMMER", "#FCE7A2"), ("HARVEST", "#F6C9A0")]):
            x = 330 + (i % 2) * 48; y = 42 + (i // 2) * 41
            cal += f'<rect x="{x}" y="{y}" width="44" height="37" rx="3" fill="{col}"/><text x="{x+22}" y="{y+33}" font-family="Inter" font-weight="800" font-size="6.5" fill="#3A2E22" text-anchor="middle">{lab}</text>'
        cal += ('<path d="M352 50 L352 68 M344 54 L360 64 M360 54 L344 64" stroke="#5A7FA0" stroke-width="2" stroke-linecap="round"/>'
                '<path d="M400 68 L400 56 M400 60 Q392 52 388 56 Q394 62 400 60 M400 58 Q408 50 412 54 Q406 60 400 58" stroke="#3E7A3A" stroke-width="2" fill="#6FAE5A" stroke-linejoin="round"/>'
                '<circle cx="352" cy="99" r="7" fill="#F2B63D"/>' + ''.join(f'<path d="M{352+11*__import__("math").cos(t*0.785):.1f} {99+11*__import__("math").sin(t*0.785):.1f} L{352+14*__import__("math").cos(t*0.785):.1f} {99+14*__import__("math").sin(t*0.785):.1f}" stroke="#F2B63D" stroke-width="2" stroke-linecap="round"/>' for t in range(8))
                + '<ellipse cx="400" cy="101" rx="10" ry="8" fill="#E07B39"/><path d="M394 95 Q394 101 395 108 M400 93 L400 109 M406 95 Q406 101 405 108" stroke="#C0612A" stroke-width="1.2" fill="none"/><rect x="398.5" y="89" width="3" height="5" rx="1" fill="#5A7A2E"/>'
                )
        # corkboard with seed packets and a delivery note, right
        cork = '<rect x="330" y="138" width="96" height="88" rx="4" fill="#C49A62" stroke="#8C6A40" stroke-width="3"/>'
        for x, y, ang, col, ic in [(338, 146, -4, "#F4E4B8", "#E0503A"), (366, 150, 3, "#DDEBC8", "#E07B39"), (394, 146, -2, "#F6D9C9", "#6FAE5A")]:
            cork += (f'<g transform="rotate({ang} {x+12} {y+18})"><rect x="{x}" y="{y}" width="24" height="34" rx="2" fill="{col}"/><circle cx="{x+12}" cy="{y+14}" r="6" fill="{ic}"/>'
                     f'<rect x="{x+4}" y="{y+25}" width="16" height="3" rx="1.5" fill="#6A5A48"/><circle cx="{x+12}" cy="{y+2}" r="2.2" fill="#C8352E"/></g>')
        cork += ('<rect x="344" y="190" width="62" height="30" rx="2" fill="#FFFFFF" transform="rotate(2 375 205)"/><circle cx="375" cy="192" r="2.2" fill="#2F6F9A"/>'
                 '<rect x="350" y="199" width="42" height="3" rx="1.5" fill="#8A929B"/><rect x="350" y="206" width="48" height="3" rx="1.5" fill="#8A929B"/><rect x="350" y="213" width="30" height="3" rx="1.5" fill="#8A929B"/>')
        # hooks with a coiled rope and a hanging lantern, left
        hooks = ('<rect x="14" y="162" width="104" height="8" rx="3" fill="#6E4A2C"/><circle cx="36" cy="172" r="3" fill="#3A3A3A"/><circle cx="92" cy="172" r="3" fill="#3A3A3A"/>'
                 '<ellipse cx="36" cy="198" rx="16" ry="22" fill="none" stroke="#C9A86A" stroke-width="5"/><ellipse cx="36" cy="198" rx="10" ry="15" fill="none" stroke="#B8955A" stroke-width="4"/>'
                 '<path d="M92 174 L92 186" stroke="#3A3A3A" stroke-width="2"/><rect x="82" y="186" width="20" height="5" rx="2" fill="#3A3A3A"/><rect x="84" y="191" width="16" height="24" rx="4" fill="#FCE7A2" stroke="#3A3A3A" stroke-width="2.5"/><rect x="82" y="214" width="20" height="5" rx="2" fill="#3A3A3A"/>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#6B4A2E"/><rect x="0" y="286" width="{PW}" height="8" fill="#8C6440"/><rect x="0" y="294" width="{PW}" height="4" fill="#4A321E"/>'
                # crate of vegetables, left
                '<path d="M14 250 L22 228 Q34 214 44 230 Z" fill="#5E9A3E"/><ellipse cx="34" cy="246" rx="22" ry="17" fill="#E07B39"/><path d="M22 236 Q20 246 24 258 M34 230 L34 262 M46 236 Q48 246 44 258" stroke="#C0612A" stroke-width="1.8" fill="none"/><rect x="32" y="224" width="5" height="9" rx="2" fill="#5A7A2E"/>'
                + ''.join(f'<path d="M{x} 260 L{x+6} 232 L{x+12} 260 Z" fill="#E8792E"/><path d="M{x+6} 232 L{x+2} 220 M{x+6} 232 L{x+6} 218 M{x+6} 232 L{x+10} 220" stroke="#5E9A3E" stroke-width="2.5" stroke-linecap="round"/>' for x in (58, 72))
                + '<circle cx="98" cy="250" r="11" fill="#C8352E"/><circle cx="94" cy="246" r="3" fill="#FFFFFF" opacity="0.35"/><path d="M98 239 L101 234" stroke="#5E9A3E" stroke-width="2.5" stroke-linecap="round"/>'
                '<rect x="8" y="254" width="110" height="34" rx="2" fill="#C9A06A"/><rect x="8" y="254" width="110" height="5" fill="#A87E4C"/><path d="M8 271 L118 271" stroke="#A87E4C" stroke-width="2"/><path d="M30 254 L30 288 M96 254 L96 288" stroke="#A87E4C" stroke-width="2.5"/>'
                # tablet with a planting spreadsheet and a mug, right
                '<rect x="334" y="232" width="92" height="56" rx="6" fill="#23262C"/><rect x="339" y="237" width="82" height="46" rx="2" fill="#F4F7F2"/><rect x="339" y="237" width="82" height="8" fill="' + a + '"/>'
                + ''.join(f'<rect x="{343 + j*20}" y="{249 + i*8}" width="16" height="5" rx="1" fill="{["#CDE8C2", "#E9EEF2", "#FCE7A2"][(i+j) % 3]}"/>' for i in range(4) for j in range(4))
                )
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFF4D6" stop-opacity="0.35"/><stop offset="1" stop-color="#FFF4D6" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{planks}<circle cx="220" cy="150" r="170" fill="url(#g)"/>
        {win}{cal}{cork}{hooks}{desk}'''
    if c["room"] == "vet_exam":
        a = c["accent"]
        # window with a tree and a fence, top left
        win = ('<rect x="14" y="18" width="104" height="120" rx="4" fill="#FFFFFF"/><rect x="20" y="24" width="92" height="108" fill="#BFE3F0"/>'
               '<rect x="20" y="100" width="92" height="32" fill="#9BCB8A"/><circle cx="54" cy="70" r="24" fill="#5FA86A"/><circle cx="74" cy="60" r="18" fill="#6FB878"/><rect x="58" y="82" width="7" height="22" fill="#7A5A3C"/>'
               + ''.join(f'<rect x="{x}" y="96" width="5" height="18" fill="#F4F1EA"/>' for x in range(24, 110, 12))
               + '<rect x="20" y="102" width="92" height="3" fill="#F4F1EA"/><path d="M66 24 L66 132 M20 78 L112 78" stroke="#FFFFFF" stroke-width="4"/>')
        # paw-print poster and appointment board, top right
        paws = ''
        for (px, py, s) in [(352, 52, 1.0), (392, 84, 0.8)]:
            paws += (f'<g transform="translate({px} {py}) scale({s})"><ellipse cx="0" cy="8" rx="11" ry="9" fill="{a}"/>'
                     f'<circle cx="-11" cy="-6" r="4.5" fill="{a}"/><circle cx="-4" cy="-12" r="4.5" fill="{a}"/><circle cx="4" cy="-12" r="4.5" fill="{a}"/><circle cx="11" cy="-6" r="4.5" fill="{a}"/></g>')
        poster = (f'<rect x="326" y="20" width="98" height="96" rx="6" fill="#FFF8EC" stroke="#D8CDB8" stroke-width="2"/>{paws}'
                  '<text x="375" y="108" font-family="Inter" font-weight="800" font-size="10" fill="#2B4A48" text-anchor="middle">WELCOME!</text>')
        board = ('<rect x="330" y="132" width="94" height="96" rx="4" fill="#FFFFFF" stroke="#B9CFCB" stroke-width="2"/><rect x="330" y="132" width="94" height="16" rx="4" fill="#2F7E7C"/>'
                 '<text x="377" y="144" font-family="Inter" font-weight="800" font-size="9" fill="#FFFFFF" text-anchor="middle">TODAY</text>')
        for i, (t, col) in enumerate([("9:00", "#8A929B"), ("10:30", a), ("11:15", "#8A929B"), ("2:00", "#8A929B")]):
            y = 160 + i * 17
            board += (f'<text x="338" y="{y+4}" font-family="Inter" font-weight="700" font-size="8" fill="#2B2F3A">{t}</text>'
                      f'<rect x="366" y="{y-3}" width="{48 if i != 1 else 50}" height="8" rx="3" fill="{col}" opacity="{1 if i == 1 else 0.5}"/>')
        board += '<text x="391" y="181" font-family="Inter" font-weight="800" font-size="6.5" fill="#FFFFFF" text-anchor="middle">BISCUIT</text>'
        shelf = ('<rect x="14" y="160" width="104" height="6" rx="2" fill="#B98A5A"/>'
                 '<rect x="20" y="128" width="0" height="0"/>'
                 '<rect x="22" y="140" width="26" height="20" rx="4" fill="#E9F2F1" stroke="#9FB8B4" stroke-width="1.5"/><rect x="22" y="136" width="26" height="6" rx="2" fill="#F28C5A"/>'
                 '<circle cx="30" cy="152" r="3" fill="#B97A4A"/><circle cx="39" cy="150" r="3" fill="#B97A4A"/><circle cx="34" cy="156" r="3" fill="#B97A4A"/>'
                 '<rect x="56" y="138" width="24" height="22" rx="3" fill="#FFFFFF" stroke="#9FB8B4" stroke-width="1.5"/><rect x="60" y="144" width="16" height="3" rx="1" fill="#2F7E7C"/><rect x="60" y="150" width="12" height="3" rx="1" fill="#8A929B"/>'
                 '<path d="M90 160 L90 146 Q90 138 98 138 L104 138 Q112 138 112 146 L112 160 Z" fill="#7FB8D8"/><rect x="94" y="132" width="14" height="8" rx="2" fill="#2F5E7A"/>')
        # beagle "Biscuit" sitting on the exam table, left
        dog = ('<g transform="translate(58 242)">'
               '<ellipse cx="0" cy="26" rx="34" ry="22" fill="#C98A4A"/><ellipse cx="4" cy="20" rx="20" ry="14" fill="#2B211C"/>'
               '<ellipse cx="-6" cy="38" rx="16" ry="10" fill="#FFFFFF"/><rect x="-22" y="34" width="10" height="14" rx="5" fill="#FFFFFF"/><rect x="8" y="34" width="10" height="14" rx="5" fill="#FFFFFF"/>'
               '<path d="M30 20 Q46 4 40 -8" stroke="#C98A4A" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M40 -8 L42 -14" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>'
               '<ellipse cx="-14" cy="-6" rx="22" ry="20" fill="#C98A4A"/><path d="M-14 -24 L-14 6" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>'
               '<ellipse cx="-16" cy="6" rx="14" ry="10" fill="#FFFFFF"/><ellipse cx="-16" cy="0" rx="5" ry="3.5" fill="#2B211C"/>'
               '<path d="M-34 -14 Q-46 6 -36 22 Q-30 12 -28 -8 Z" fill="#8A5A30"/><path d="M6 -14 Q18 6 8 22 Q2 12 0 -8 Z" fill="#8A5A30"/>'
               '<circle cx="-23" cy="-10" r="3.2" fill="#2B211C"/><circle cx="-5" cy="-10" r="3.2" fill="#2B211C"/><circle cx="-22" cy="-11" r="1" fill="#FFFFFF"/><circle cx="-4" cy="-11" r="1" fill="#FFFFFF"/>'
               f'<path d="M-30 14 Q-16 22 -2 14" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="-16" cy="20" r="3.5" fill="#F2C14E"/>'
               '</g>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#B7C4C9"/><rect x="0" y="286" width="{PW}" height="8" fill="#D9E2E5"/><rect x="0" y="294" width="{PW}" height="4" fill="#8E9CA2"/>'
                '<rect x="6" y="276" width="114" height="12" rx="4" fill="#4E8A86"/>'
                # monitor with a SOAP note on the right
                '<rect x="330" y="236" width="96" height="50" rx="5" fill="#1E2328"/><rect x="335" y="241" width="86" height="40" rx="2" fill="#F4F7F8"/>'
                '<text x="341" y="251" font-family="Inter" font-weight="800" font-size="7" fill="#2F7E7C">SOAP</text>'
                '<rect x="341" y="256" width="60" height="3" rx="1.5" fill="#8A929B"/><rect x="341" y="263" width="70" height="3" rx="1.5" fill="#8A929B"/><rect x="341" y="270" width="50" height="3" rx="1.5" fill="#8A929B"/>'
                '<rect x="372" y="286" width="12" height="6" fill="#1E2328"/>'
                # mug
                '<rect x="300" y="262" width="20" height="24" rx="3" fill="#F28C5A"/><path d="M320 268 Q328 270 320 280" stroke="#F28C5A" stroke-width="3" fill="none"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFF4D6" stop-opacity="0.3"/><stop offset="1" stop-color="#FFF4D6" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><rect x="0" y="200" width="{PW}" height="8" fill="#FFFFFF" opacity="0.5"/><circle cx="220" cy="140" r="160" fill="url(#g)"/>
        {win}{shelf}{poster}{board}{desk}{dog}'''
    if c["room"] == "interp_booth":
        a = c["accent"]
        # booth glass looking out over a conference hall
        hall = ('<rect x="8" y="16" width="424" height="196" rx="6" fill="#3A332E"/><rect x="16" y="24" width="408" height="180" rx="3" fill="#1F2A36"/>'
                '<rect x="16" y="24" width="408" height="70" fill="#27384A"/><rect x="16" y="94" width="408" height="10" fill="#32475C"/>'
                '<rect x="330" y="36" width="84" height="50" rx="3" fill="#E9EEF2"/><rect x="336" y="42" width="72" height="8" rx="2" fill="' + a + '"/>'
                '<rect x="338" y="56" width="50" height="4" rx="2" fill="#7A8A99"/><rect x="338" y="64" width="62" height="4" rx="2" fill="#7A8A99"/><rect x="338" y="72" width="40" height="4" rx="2" fill="#7A8A99"/>'
                '<rect x="52" y="56" width="30" height="40" rx="2" fill="#6B4A36"/><rect x="48" y="52" width="38" height="7" rx="2" fill="#8A6248"/><circle cx="67" cy="44" r="7" fill="#C9A07C"/><path d="M58 56 Q67 48 76 56 Z" fill="#2F3E66"/>'
                '<path d="M67 52 L67 46" stroke="#AAB4BE" stroke-width="1.5"/>')
        seats = ''
        for r, (y, rr) in enumerate([(118, 9), (142, 10), (168, 11)]):
            for i, x in enumerate(range(24 + r * 8, 424, 26)):
                col = ["#3C4A5A", "#4A3E52", "#3E5048", "#56463C"][(i + r) % 4]
                seats += f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{col}"/><path d="M{x-rr-3} {y+rr+12} Q{x} {y+rr-4} {x+rr+3} {y+rr+12} Z" fill="{col}"/>'
        seats = f'<g clip-path="url(#hallclip)">{seats}</g>'
        glass = ('<path d="M16 24 L120 24 L40 204 L16 204 Z" fill="#FFFFFF" opacity="0.05"/><path d="M380 24 L424 24 L424 90 Z" fill="#FFFFFF" opacity="0.05"/>'
                 '<path d="M220 24 L220 204" stroke="#3A332E" stroke-width="6"/>')
        notes = ''
        for x, y, ang, col, t in [(22, 150, -4, "#FCE7A2", "EN→FR"), (74, 158, 3, "#BFE6E2", "TERMS"), (360, 146, 4, "#F6C9C0", "Q&amp;A")]:
            notes += (f'<g transform="rotate({ang} {x+24} {y+22})"><rect x="{x}" y="{y}" width="48" height="44" fill="{col}"/>'
                      f'<text x="{x+24}" y="{y+15}" font-family="Inter" font-weight="800" font-size="9" fill="#2B2F3A" text-anchor="middle">{t}</text>'
                      f'<rect x="{x+6}" y="{y+22}" width="34" height="3" rx="1.5" fill="#6A6F78"/><rect x="{x+6}" y="{y+29}" width="28" height="3" rx="1.5" fill="#6A6F78"/><rect x="{x+6}" y="{y+36}" width="32" height="3" rx="1.5" fill="#6A6F78"/></g>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#6E5A48"/><rect x="0" y="286" width="{PW}" height="8" fill="#8C735C"/><rect x="0" y="294" width="{PW}" height="4" fill="#4E3F33"/>'
                # interpreter console with channel buttons and a gooseneck mic, left
                '<rect x="10" y="252" width="96" height="36" rx="5" fill="#2A2D33"/><rect x="16" y="258" width="38" height="12" rx="2" fill="#0F2A24"/>'
                f'<text x="35" y="267.5" font-family="Inter" font-weight="800" font-size="8" fill="{a}" text-anchor="middle">CH 2</text>'
                '<circle cx="66" cy="264" r="5" fill="#4A4F58"/><circle cx="82" cy="264" r="5" fill="#4A4F58"/><rect x="60" y="275" width="40" height="8" rx="4" fill="#C8352E"/>'
                '<rect x="16" y="276" width="10" height="7" rx="2" fill="#4A4F58"/><rect x="30" y="276" width="10" height="7" rx="2" fill="#4A4F58"/><rect x="44" y="276" width="10" height="7" rx="2" fill="#4A4F58"/>'
                '<path d="M92 254 C92 228 82 214 100 198" stroke="#2A2D33" stroke-width="4" fill="none"/><rect x="96" y="186" width="10" height="16" rx="4" fill="#2A2D33" transform="rotate(30 101 194)"/>'
                '<circle cx="97" cy="210" r="2.6" fill="#E84A3F"/>'
                # stacked dictionaries, right
                '<rect x="356" y="268" width="76" height="18" rx="2" fill="#2F5E7A"/><rect x="356" y="268" width="6" height="18" fill="#22465C"/><rect x="380" y="274" width="34" height="5" rx="1" fill="#E3C46E"/>'
                '<rect x="362" y="252" width="66" height="16" rx="2" fill="#8E3A2E"/><rect x="362" y="252" width="6" height="16" fill="#6E2A20"/><rect x="384" y="257" width="28" height="5" rx="1" fill="#E3C46E"/>'
                '<rect x="352" y="238" width="72" height="14" rx="2" fill="#3E6A4A"/><rect x="352" y="238" width="6" height="14" fill="#2C4E36"/><rect x="376" y="242" width="30" height="5" rx="1" fill="#E3C46E"/>'
                # water glass
                '<path d="M326 252 L346 252 L343 286 L329 286 Z" fill="#CFE6F0" opacity="0.7"/><path d="M328 264 L344 264 L343 286 L329 286 Z" fill="#9FCDE0" opacity="0.7"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <clipPath id="hallclip"><rect x="16" y="24" width="408" height="180"/></clipPath>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE6B0" stop-opacity="0.18"/><stop offset="1" stop-color="#FFE6B0" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        {hall}{seats}{glass}<circle cx="220" cy="120" r="150" fill="url(#g)"/>{notes}{desk}'''
    if c["room"] == "photo_studio":
        a = c["accent"]
        # seamless paper roll on a crossbar, top left
        roll = ('<path d="M14 18 L186 18" stroke="#15171B" stroke-width="5"/><rect x="18" y="10" width="164" height="18" rx="9" fill="#C9CFD6"/>'
                '<path d="M24 28 L176 28 L176 150 Q100 170 24 150 Z" fill="#B7BEC6"/><path d="M24 28 L176 28 L176 60 L24 60 Z" fill="#A9B0B9" opacity="0.6"/>'
                '<path d="M10 14 L10 290 M190 14 L190 290" stroke="#15171B" stroke-width="5"/>'
                '<path d="M10 290 L-6 300 M10 290 L24 300 M190 290 L174 300 M190 290 L206 300" stroke="#15171B" stroke-width="4"/>')
        # softbox on a stand, right
        soft = ('<path d="M360 30 L430 52 L430 160 L360 182 Z" fill="#101215"/><path d="M366 40 L424 58 L424 154 L366 172 Z" fill="#FFF6E2"/>'
                '<path d="M366 40 L424 58 L424 154 L366 172 Z" fill="url(#sb)"/><rect x="342" y="94" width="20" height="24" rx="3" fill="#2A2D33"/>'
                '<path d="M352 118 L352 284 M352 284 L332 296 M352 284 L372 296 M352 284 L352 298" stroke="#15171B" stroke-width="4"/>')
        # contact sheet with grease-pencil marks, pinned centre-left below roll
        cs = '<rect x="14" y="146" width="106" height="98" rx="2" fill="#F4F1EA" transform="rotate(-2 67 195)"/>'
        tones = ["#6E7A88", "#8A6E5A", "#5E7064", "#9A8A70", "#4E5A6A", "#7C6A7E", "#6A7E70", "#8C7A62", "#5A6676"]
        g = ''
        for i, col in enumerate(tones):
            x, y = 21 + (i % 3) * 32, 154 + (i // 3) * 29
            g += f'<rect x="{x}" y="{y}" width="28" height="22" fill="{col}"/><circle cx="{x+14}" cy="{y+9}" r="4" fill="#E9D8C2" opacity="0.7"/><path d="M{x} {y+22} L{x+8} {y+14} L{x+16} {y+19} L{x+28} {y+10} L{x+28} {y+22} Z" fill="#000" opacity="0.25"/>'
        g += '<ellipse cx="67" cy="194" rx="19" ry="15" fill="none" stroke="#D43A2F" stroke-width="2.5"/><path d="M23 214 L47 234 M47 214 L23 234" stroke="#D43A2F" stroke-width="2.5"/>'
        cs += f'<g transform="rotate(-2 67 195)">{g}</g><circle cx="67" cy="148" r="4" fill="{a}"/>'
        lamp = '<path d="M232 0 L232 22" stroke="#15171B" stroke-width="3"/><path d="M212 42 Q214 22 232 22 Q250 22 252 42 Z" fill="#2F6F7A"/><ellipse cx="232" cy="42" rx="20" ry="4" fill="#FFE6B0"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#5C4A3C"/><rect x="0" y="286" width="{PW}" height="8" fill="#7A6250"/><rect x="0" y="294" width="{PW}" height="4" fill="#3E3128"/>'
                # laptop with an edit on screen, right
                '<path d="M318 286 L328 236 L428 236 L420 286 Z" fill="#B8C0C8"/><path d="M323 282 L332 240 L423 240 L415 282 Z" fill="#14161A"/>'
                '<path d="M334 276 L340 248 L392 248 L386 276 Z" fill="#6E8AA0"/><path d="M334 276 L350 260 L362 268 L378 254 L386 276 Z" fill="#3E5A44"/><circle cx="375" cy="254" r="3.5" fill="#F6D58A"/>'
                f'<rect x="396" y="250" width="20" height="3" rx="1.5" fill="{a}"/><rect x="396" y="258" width="16" height="3" rx="1.5" fill="#8A929B"/><rect x="396" y="266" width="18" height="3" rx="1.5" fill="#8A929B"/>'
                '<rect x="310" y="284" width="118" height="6" rx="3" fill="#D3D9DE"/>'
                # lens on the desk, left
                '<rect x="40" y="250" width="34" height="38" rx="5" fill="#1E2025"/><rect x="40" y="256" width="34" height="5" fill="#3A3D44"/><rect x="40" y="268" width="34" height="3" fill="#D43A2F"/>'
                '<ellipse cx="57" cy="250" rx="17" ry="5" fill="#2E3138"/><ellipse cx="57" cy="250" rx="11" ry="3" fill="#4C6A86"/>'
                # SD cards
                '<path d="M92 278 L110 278 L114 282 L114 290 L92 290 Z" fill="#2A5DB0" transform="rotate(-8 103 284)"/><path d="M106 280 L124 280 L128 284 L128 292 L106 292 Z" fill="#D43A2F" transform="rotate(6 117 286)"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <linearGradient id="sb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.6"/><stop offset="1" stop-color="#FFE3A8" stop-opacity="0"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE6B0" stop-opacity="0.22"/><stop offset="1" stop-color="#FFE6B0" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="80" r="150" fill="url(#g)"/>
        {roll}{soft}{cs}{lamp}{desk}'''
    if c["room"] == "community_office":
        a = c["accent"]
        board = ('<rect x="10" y="28" width="168" height="190" rx="5" fill="#7A5A3E"/><rect x="16" y="34" width="156" height="178" rx="3" fill="#C9A57A"/>'
                 '<rect x="40" y="40" width="108" height="18" rx="3" fill="#2F5E4E"/><text x="94" y="53" font-family="Inter" font-weight="800" font-size="10" fill="#FFF4E6" text-anchor="middle" letter-spacing="1.5">RESOURCES</text>')
        flyers = [(24, 66, -3, "#FFFDF4", "#E8735A"), (96, 64, 2, "#DDEBF5", "#3D7DD8"), (22, 140, 3, "#E4F1E0", "#5FA36B"), (98, 138, -2, "#FCE7B2", "#B5843A")]
        for i, (x, y, ang, col, hd) in enumerate(flyers):
            tabs = ''.join(f'<rect x="{x+4+j*9}" y="{y+52}" width="7" height="11" fill="{col}" stroke="#B9A88A" stroke-width="0.6"/>' for j in range(6) if i % 2 == 0 and j != 3)
            board += (f'<g transform="rotate({ang} {x+33} {y+28})"><rect x="{x}" y="{y}" width="66" height="54" fill="{col}" stroke="#B9A88A" stroke-width="0.8"/>'
                      f'<rect x="{x}" y="{y}" width="66" height="12" fill="{hd}"/><rect x="{x+6}" y="{y+18}" width="40" height="4" rx="2" fill="#2B2F3A"/>'
                      f'<rect x="{x+6}" y="{y+27}" width="52" height="3" rx="1.5" fill="#8A929B"/><rect x="{x+6}" y="{y+34}" width="46" height="3" rx="1.5" fill="#8A929B"/><rect x="{x+6}" y="{y+41}" width="30" height="3" rx="1.5" fill="#8A929B"/>{tabs}</g>'
                      f'<circle cx="{x+33}" cy="{y+3}" r="3.2" fill="{["#E8735A", "#2F5E4E", "#3D7DD8", "#E8735A"][i]}"/>')
        win = ('<rect x="300" y="30" width="126" height="130" rx="4" fill="#F8F2EA"/><rect x="306" y="36" width="114" height="118" fill="#BFDDEB"/>'
               '<path d="M306 120 Q340 96 372 112 Q396 100 420 110 L420 154 L306 154 Z" fill="#9CC59A"/><path d="M306 134 Q350 118 420 132 L420 154 L306 154 Z" fill="#7FB07D"/>'
               '<rect x="324" y="96" width="26" height="30" fill="#E9D8C2"/><path d="M320 98 L337 82 L354 98 Z" fill="#C46A4E"/><rect x="333" y="110" width="8" height="16" fill="#8A6A4C"/>'
               '<path d="M363 36 L363 154 M306 95 L420 95" stroke="#F8F2EA" stroke-width="6"/><rect x="296" y="156" width="134" height="8" rx="2" fill="#E9DCCB"/>')
        plant = ('<path d="M398 156 Q382 120 392 100 M404 156 Q404 116 418 102 M400 156 Q410 128 426 124" stroke="#3F7A50" stroke-width="3" fill="none"/>'
                 '<ellipse cx="390" cy="102" rx="9" ry="5" fill="#4E9A62" transform="rotate(-50 390 102)"/><ellipse cx="418" cy="104" rx="9" ry="5" fill="#4E9A62" transform="rotate(30 418 104)"/>'
                 '<ellipse cx="424" cy="124" rx="9" ry="5" fill="#5FAF72" transform="rotate(10 424 124)"/><ellipse cx="386" cy="126" rx="8" ry="4.5" fill="#5FAF72" transform="rotate(-70 386 126)"/>'
                 f'<path d="M388 140 L412 140 L408 160 L392 160 Z" fill="{a}"/>')
        cab = ('<rect x="330" y="186" width="96" height="104" rx="4" fill="#8E9AA6"/><rect x="336" y="192" width="84" height="44" rx="2" fill="#A7B2BC"/><rect x="336" y="242" width="84" height="44" rx="2" fill="#A7B2BC"/>'
               '<rect x="366" y="208" width="24" height="6" rx="3" fill="#5A6470"/><rect x="366" y="258" width="24" height="6" rx="3" fill="#5A6470"/>'
               '<rect x="364" y="196" width="28" height="9" fill="#FFFDF4" stroke="#5A6470" stroke-width="0.8"/><rect x="364" y="246" width="28" height="9" fill="#FFFDF4" stroke="#5A6470" stroke-width="0.8"/>')
        lamp = '<path d="M232 0 L232 26" stroke="#3A2E24" stroke-width="2.5"/><path d="M210 48 Q212 26 232 26 Q252 26 254 48 Z" fill="#2F5E4E"/><ellipse cx="232" cy="48" rx="22" ry="4" fill="#FFE6B0"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#A9825E"/><rect x="0" y="286" width="{PW}" height="8" fill="#C49C74"/><rect x="0" y="294" width="{PW}" height="4" fill="#7E5E42"/>'
                '<rect x="10" y="276" width="74" height="10" rx="2" fill="#E8B04A"/><rect x="14" y="266" width="70" height="10" rx="2" fill="#6FA0C8"/><rect x="8" y="256" width="72" height="10" rx="2" fill="#E8735A"/><rect x="12" y="246" width="66" height="10" rx="2" fill="#F4ECDD"/>'
                '<rect x="80" y="244" width="8" height="10" rx="1" fill="#2F5E4E"/>'
                '<rect x="96" y="254" width="22" height="32" rx="5" fill="#F4ECDD"/><path d="M118 262 Q130 263 128 273 Q126 281 118 279" stroke="#F4ECDD" stroke-width="4" fill="none"/>'
                f'<path d="M100 266 Q107 260 114 266" stroke="{a}" stroke-width="3" fill="none"/><path d="M104 246 Q100 240 105 234" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.45" stroke-linecap="round"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE6B0" stop-opacity="0.3"/><stop offset="1" stop-color="#FFE6B0" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="80" r="150" fill="url(#g)"/>
        {board}{win}{plant}{cab}{lamp}{desk}'''
    if c["room"] == "pm_office":
        a = c["accent"]
        cols = [("TO DO", 22), ("DOING", 72), ("DONE", 122)]
        kb = ('<rect x="10" y="26" width="176" height="200" rx="6" fill="#F4F1EA"/><rect x="10" y="26" width="176" height="200" rx="6" fill="none" stroke="#8C8496" stroke-width="3"/>'
              '<path d="M68 40 L68 216 M126 40 L126 216" stroke="#C9C2B6" stroke-width="2"/>')
        for t, x in cols:
            kb += f'<text x="{x+22}" y="46" font-family="Inter" font-weight="800" font-size="9" fill="#3B2E4A" text-anchor="middle" letter-spacing="1">{t}</text>'
        cards = [(18, 56, "#F6D365"), (18, 92, "#9FE2BF"), (18, 128, "#F7A8B8"), (18, 164, "#F6D365"),
                 (76, 56, "#9FC9F2"), (76, 92, "#F6D365"), (134, 56, "#9FE2BF"), (134, 92, "#9FE2BF"), (134, 128, "#9FC9F2")]
        for i, (x, y, col) in enumerate(cards):
            r = (-3, 2, -1, 3, 1, -2, 2, -3, 1)[i]
            kb += (f'<g transform="rotate({r} {x+22} {y+14})"><rect x="{x}" y="{y}" width="44" height="28" rx="2" fill="{col}"/>'
                   f'<rect x="{x+5}" y="{y+7}" width="30" height="3" rx="1.5" fill="#4A3E2A" opacity="0.6"/><rect x="{x+5}" y="{y+14}" width="22" height="3" rx="1.5" fill="#4A3E2A" opacity="0.6"/>'
                   + (f'<path d="M{x+30} {y+20} L{x+34} {y+24} L{x+40} {y+16}" stroke="#2F7A4A" stroke-width="2.5" fill="none" stroke-linecap="round"/>' if x == 134 else '') + '</g>')
        kb += f'<circle cx="88" cy="140" r="7" fill="{a}"/><circle cx="88" cy="140" r="2.5" fill="#3B2E4A"/>'
        gantt = ('<rect x="284" y="30" width="146" height="112" rx="5" fill="#14101C"/><rect x="290" y="36" width="134" height="100" rx="3" fill="#251E33"/>'
                 '<rect x="298" y="44" width="50" height="5" rx="2.5" fill="#C9C2D6"/>'
                 + ''.join(f'<path d="M{x} 56 L{x} 130" stroke="#3A3148" stroke-width="1"/>' for x in range(300, 424, 18)))
        for i, (x, w, col) in enumerate([(300, 40, "#4FB3BF"), (330, 34, "#4FB3BF"), (352, 30, "#9FE2BF"), (370, 26, "#F7A8B8"), (388, 30, a)]):
            y = 62 + i * 13
            gantt += f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="3" fill="{col}"/>'
        gantt += f'<path d="M340 66 L340 74 L352 75" stroke="#C9C2D6" stroke-width="1.5" fill="none"/><path d="M412 122 L418 128 L412 134 L406 128 Z" fill="{a}"/><path d="M404 56 L404 136" stroke="#E5684C" stroke-width="1.5" stroke-dasharray="3 3"/>'
        gantt += '<rect x="352" y="142" width="12" height="14" fill="#14101C"/><rect x="336" y="154" width="44" height="6" rx="3" fill="#14101C"/>'
        cal = ('<rect x="314" y="172" width="96" height="92" rx="4" fill="#F4F1EA"/><rect x="314" y="172" width="96" height="20" rx="4" fill="#E5684C"/>'
               '<text x="362" y="186" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">LAUNCH</text>')
        for r in range(4):
            for k in range(6):
                x, y = 320 + k * 15, 198 + r * 16
                cal += f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" fill="{"#E5684C" if (r, k) == (2, 4) else "#DCD5C8"}"/>'
        cal += '<path d="M380 230 L392 244 M392 230 L380 244" stroke="#FFFFFF" stroke-width="0"/><path d="M386 228 L386 212 L398 216 L386 220" stroke="#3B2E4A" stroke-width="2" fill="#F2B84B"/>'
        lamp = '<path d="M232 0 L232 24" stroke="#14101C" stroke-width="3"/><path d="M212 44 Q214 24 232 24 Q250 24 252 44 Z" fill="#7A5C8E"/><ellipse cx="232" cy="44" rx="20" ry="4" fill="#FFE3A3"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#B89C74"/><rect x="0" y="286" width="{PW}" height="8" fill="#D2B98E"/><rect x="0" y="294" width="{PW}" height="4" fill="#8E7454"/>'
                '<path d="M330 286 L340 246 L420 246 L412 286 Z" fill="#B8C0C8"/><path d="M335 282 L344 250 L415 250 L407 282 Z" fill="#251E33"/>'
                '<rect x="348" y="258" width="22" height="4" rx="2" fill="#4FB3BF"/><rect x="356" y="266" width="28" height="4" rx="2" fill="#9FE2BF"/><rect x="368" y="274" width="30" height="4" rx="2" fill="#F2B84B"/>'
                '<rect x="322" y="284" width="100" height="6" rx="3" fill="#D3D9DE"/>'
                f'<rect x="36" y="252" width="28" height="34" rx="5" fill="#F4F1EA"/><path d="M64 260 Q78 262 76 272 Q74 280 64 278" stroke="#F4F1EA" stroke-width="5" fill="none"/><rect x="36" y="262" width="28" height="8" fill="{c["outfit"]}"/>'
                '<path d="M50 242 Q44 234 50 226" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.4" stroke-linecap="round"/>'
                '<rect x="86" y="270" width="54" height="16" rx="3" fill="#F4F1EA" transform="rotate(-4 113 278)"/><rect x="90" y="266" width="54" height="14" rx="3" fill="#E9A23B" transform="rotate(3 117 273)"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE3A3" stop-opacity="0.26"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="74" r="140" fill="url(#g)"/>
        {kb}{gantt}{cal}{lamp}{desk}'''
    if c["room"] == "library_nook":
        books = ''
        cols = ["#C8553D", "#F2B84B", "#3D7DD8", "#E9E2D0", "#8AB17D", "#7A3E5C", "#2B2F3A", "#E07A5F", "#5FA3A3"]
        for si, y in enumerate((96, 172, 248)):
            x, k = 18, si * 3
            while x < 150:
                w = 9 + (k * 5) % 8; h = 50 + (k * 7) % 18; lean = 8 if (k % 7 == 5) else 0
                col = cols[k % len(cols)]
                books += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="1.5" fill="{col}" transform="rotate({lean} {x+w} {y})"/><rect x="{x+2}" y="{y-h+8}" width="{w-4}" height="3" fill="#FFFFFF" opacity="0.35" transform="rotate({lean} {x+w} {y})"/>'
                x += w + 2 + (6 if lean else 0); k += 1
        shelf = ('<rect x="8" y="20" width="166" height="268" rx="4" fill="#5A3B28"/><rect x="14" y="26" width="154" height="256" fill="#3A2618"/>'
                 + ''.join(f'<rect x="10" y="{y}" width="162" height="8" rx="2" fill="#7A5236"/>' for y in (96, 172, 248)) + books)
        board = ('<rect x="290" y="30" width="138" height="150" rx="5" fill="#8A5A3C"/><rect x="296" y="36" width="126" height="138" rx="3" fill="#C9A57A"/>'
                 '<rect x="318" y="42" width="82" height="16" rx="3" fill="#2B2F3A"/><text x="359" y="54" font-family="Inter" font-weight="800" font-size="10" fill="#F2B84B" text-anchor="middle" letter-spacing="1.5">JOBS BOARD</text>')
        for i, (x, y, ang, col) in enumerate([(302, 66, -4, "#FFFDF4"), (362, 64, 3, "#FCE7B2"), (304, 120, 2, "#DDEFE4"), (364, 118, -3, "#FFFDF4")]):
            tabs = ''.join(f'<rect x="{x+3+j*9}" y="{y+40}" width="7" height="12" fill="{col}" stroke="#B9A88A" stroke-width="0.6"/>' for j in range(6) if not (i == 1 and j == 2))
            board += (f'<g transform="rotate({ang} {x+27} {y+24})"><rect x="{x}" y="{y}" width="56" height="40" fill="{col}" stroke="#B9A88A" stroke-width="0.8"/>'
                      f'<rect x="{x+6}" y="{y+6}" width="30" height="5" rx="2" fill="#2B2F3A"/><rect x="{x+6}" y="{y+16}" width="42" height="3" rx="1.5" fill="#8A929B"/>'
                      f'<rect x="{x+6}" y="{y+23}" width="36" height="3" rx="1.5" fill="#8A929B"/><rect x="{x+6}" y="{y+30}" width="16" height="5" rx="2" fill="{["#C8553D", "#3D7DD8", "#5FA36B", "#7A3E5C"][i]}"/>{tabs}</g>'
                      f'<circle cx="{x+28}" cy="{y+3}" r="3" fill="#C8553D"/>')
        lamp = ('<path d="M232 0 L232 30" stroke="#1A2A24" stroke-width="2.5"/><path d="M208 52 Q210 30 232 30 Q254 30 256 52 Z" fill="#2F6F5A"/>'
                '<ellipse cx="232" cy="52" rx="24" ry="4" fill="#FFE7A8"/>')
        clock = ('<circle cx="392" cy="214" r="24" fill="#F4F1E6" stroke="#2B2F3A" stroke-width="4"/>'
                 '<path d="M392 214 L392 199 M392 214 L402 220" stroke="#2B2F3A" stroke-width="3" stroke-linecap="round"/><circle cx="392" cy="214" r="2.5" fill="#C8553D"/>')
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#8A6244"/><rect x="0" y="286" width="{PW}" height="8" fill="#A87C58"/><rect x="0" y="294" width="{PW}" height="4" fill="#5E4230"/>'
                '<rect x="8" y="268" width="62" height="10" rx="2" fill="#3D7DD8"/><rect x="12" y="258" width="54" height="10" rx="2" fill="#E9E2D0"/><rect x="6" y="278" width="68" height="10" rx="2" fill="#C8553D"/>'
                '<rect x="74" y="256" width="20" height="30" rx="4" fill="#F4F1E6"/><path d="M74 262 Q65 262 66 271 Q67 279 74 278" stroke="#F4F1E6" stroke-width="3.5" fill="none"/>'
                '<rect x="74" y="262" width="20" height="7" fill="#7FA38A"/><path d="M80 250 Q77 244 82 238 M88 250 Q85 244 90 238" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.5" stroke-linecap="round"/>'
                '<path d="M332 286 L344 244 L422 244 L414 286 Z" fill="#B8C0C8"/><path d="M337 282 L347 248 L417 248 L410 282 Z" fill="#F7F7F4"/>'
                '<rect x="352" y="254" width="12" height="12" rx="2" fill="#7A3E5C"/><rect x="368" y="255" width="30" height="4" rx="2" fill="#2B2F3A"/><rect x="368" y="262" width="22" height="2.5" rx="1" fill="#8A929B"/>'
                '<rect x="350" y="270" width="52" height="2.5" rx="1" fill="#8A929B"/><rect x="349" y="276" width="44" height="2.5" rx="1" fill="#8A929B"/>'
                '<rect x="324" y="284" width="98" height="6" rx="3" fill="#D3D9DE"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE7A8" stop-opacity="0.32"/><stop offset="1" stop-color="#FFE7A8" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="90" r="150" fill="url(#g)"/>
        {shelf}{board}{clock}{lamp}{desk}'''
    if c["room"] == "data_desk":
        a = c["accent"]
        scr = ('<rect x="14" y="34" width="176" height="118" rx="6" fill="#0A1418"/><rect x="20" y="40" width="164" height="104" rx="3" fill="#13262E"/>'
               '<rect x="28" y="48" width="44" height="5" rx="2.5" fill="#9FC9D6"/><rect x="28" y="58" width="28" height="3" rx="1.5" fill="#4E6F7A"/>')
        for i, h in enumerate([34, 46, 40, 58, 52, 30, 44]):
            scr += f'<rect x="{30 + i*14}" y="{132 - h}" width="9" height="{h}" rx="1.5" fill="{"#E5684C" if i == 5 else "#4FB3BF"}"/>'
        scr += f'<path d="M132 120 L144 104 L156 110 L168 86 L178 92" stroke="{a}" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        scr += ''.join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{a}"/>' for x, y in [(132, 120), (144, 104), (156, 110), (168, 86), (178, 92)])
        scr += '<rect x="132" y="50" width="44" height="22" rx="3" fill="#1D3640"/><rect x="137" y="55" width="20" height="4" rx="2" fill="#9FC9D6"/><rect x="137" y="63" width="30" height="5" rx="2" fill="#7EE0A1"/>'
        scr += '<rect x="96" y="152" width="12" height="16" fill="#0A1418"/><rect x="80" y="166" width="44" height="6" rx="3" fill="#0A1418"/>'
        wb = ('<rect x="290" y="30" width="138" height="112" rx="5" fill="#E9EEF0"/><rect x="290" y="30" width="138" height="112" rx="5" fill="none" stroke="#9AA9B2" stroke-width="3"/>'
              '<path d="M304 50 L360 50 L352 64 L312 64 Z M314 70 L350 70 L344 84 L320 84 Z M322 90 L342 90 L338 104 L326 104 Z" fill="#4FB3BF" opacity="0.85"/>'
              '<text x="372" y="62" font-family="Inter" font-weight="700" font-size="11" fill="#2B3A44">visit</text>'
              '<text x="364" y="82" font-family="Inter" font-weight="700" font-size="11" fill="#2B3A44">form</text>'
              '<text x="352" y="102" font-family="Inter" font-weight="700" font-size="11" fill="#E5684C">sign-up ?</text>'
              '<path d="M304 120 L412 120 M304 130 L380 130" stroke="#7A8A94" stroke-width="2.5" stroke-linecap="round"/>'
              '<rect x="290" y="142" width="138" height="5" fill="#9AA9B2"/>')
        notes = ''.join(f'<rect x="{x}" y="{y}" width="30" height="30" fill="{col}" transform="rotate({r} {x+15} {y+15})"/><path d="M{x+5} {y+11} L{x+24} {y+11} M{x+5} {y+18} L{x+20} {y+18}" stroke="#5A4A2A" stroke-width="2" opacity="0.6" transform="rotate({r} {x+15} {y+15})"/>' for x, y, col, r in [(316, 170, "#F6D365", -4), (354, 176, "#9FE2BF", 3), (392, 168, "#F7A8B8", -2)])
        lamp = '<path d="M232 0 L232 20" stroke="#0A1418" stroke-width="3"/><path d="M210 40 L218 20 L246 20 L254 40 Z" fill="#2F4F5A"/><ellipse cx="232" cy="41" rx="22" ry="4" fill="#FFE3A3"/>'
        desk = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#3A4A52"/><rect x="0" y="286" width="{PW}" height="8" fill="#5C6F78"/><rect x="0" y="294" width="{PW}" height="4" fill="#26333A"/>'
                '<path d="M326 286 L336 244 L418 244 L410 286 Z" fill="#B8C0C8"/><path d="M331 282 L340 248 L413 248 L405 282 Z" fill="#13262E"/>'
                '<rect x="346" y="256" width="40" height="4" rx="2" fill="#7EE0A1"/><rect x="344" y="264" width="52" height="3" rx="1.5" fill="#4FB3BF"/><rect x="342" y="271" width="34" height="3" rx="1.5" fill="#9FC9D6"/>'
                '<rect x="318" y="284" width="100" height="6" rx="3" fill="#D3D9DE"/>'
                f'<rect x="34" y="250" width="30" height="36" rx="5" fill="{a}"/><path d="M64 258 Q78 260 76 272 Q74 280 64 278" stroke="{a}" stroke-width="5" fill="none"/><ellipse cx="49" cy="252" rx="13" ry="3" fill="#5A3A22"/>'
                '<path d="M52 240 Q46 232 52 224 M44 240 Q38 232 44 224" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.4" stroke-linecap="round"/>'
                '<path d="M96 286 L92 262 L118 262 L114 286 Z" fill="#D9D3C6"/><path d="M105 262 Q92 236 82 234 Q92 250 102 262 M105 262 Q108 230 118 218 Q116 244 108 262 M105 262 Q124 244 134 246 Q120 256 110 262" fill="#5FA36B"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE3A3" stop-opacity="0.28"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="70" r="140" fill="url(#g)"/>
        {scr}{wb}{notes}{lamp}{desk}'''
    if c["room"] == "kitchen":
        tiles = ''.join(f'<rect x="{x + (14 if (y//20) % 2 else 0)}" y="{y}" width="26" height="18" rx="2" fill="#FFFFFF" opacity="0.55"/>' for y in range(0, 290, 20) for x in range(-14, 440, 28))
        rail = '<rect x="12" y="38" width="168" height="6" rx="3" fill="#8A929B"/>'
        pans = ''
        for x, r, col in [(40, 22, "#B8BEC5"), (98, 28, "#2B2F36"), (154, 18, "#C98A4B")]:
            pans += (f'<path d="M{x} 44 L{x} 58" stroke="#5A626C" stroke-width="2.5"/><rect x="{x-3}" y="56" width="6" height="34" rx="3" fill="#3D4652"/>'
                     f'<circle cx="{x}" cy="{90+r}" r="{r}" fill="{col}"/><circle cx="{x}" cy="{90+r}" r="{r-5}" fill="#000000" opacity="0.12"/>'
                     f'<path d="M{x-r*0.5:.0f} {90+r*0.5:.0f} Q{x} {90+r*0.2:.0f} {x+r*0.4:.0f} {90+r*0.45:.0f}" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.4" stroke-linecap="round"/>')
        shelf = '<rect x="12" y="196" width="150" height="7" rx="2" fill="#9AA3AD"/>'
        for i, (col, lid) in enumerate([("#E9C46A", "#C8352E"), ("#F4A261", "#2B2F36"), ("#8AB17D", "#C8352E"), ("#E76F51", "#2B2F36"), ("#F1E3C8", "#C8352E")]):
            x = 18 + i * 29
            shelf += f'<rect x="{x}" y="164" width="24" height="32" rx="4" fill="#FFFFFF" opacity="0.85"/><rect x="{x+3}" y="174" width="18" height="20" rx="2" fill="{col}"/><rect x="{x-1}" y="160" width="26" height="7" rx="2" fill="{lid}"/>'
        tickets = '<rect x="292" y="36" width="140" height="7" rx="3" fill="#8A929B"/>'
        for i, ang in enumerate([-3, 2, -2, 4]):
            x = 298 + i * 34
            tickets += (f'<g transform="rotate({ang} {x+14} 44)"><rect x="{x}" y="42" width="28" height="56" fill="#FFFDF4" stroke="#D6CFBF" stroke-width="1"/>'
                        f'<rect x="{x+4}" y="50" width="18" height="3" rx="1.5" fill="#3D3552"/><rect x="{x+4}" y="58" width="14" height="2.5" rx="1" fill="#9AA6B2"/>'
                        f'<rect x="{x+4}" y="64" width="20" height="2.5" rx="1" fill="#9AA6B2"/><rect x="{x+4}" y="70" width="12" height="2.5" rx="1" fill="#9AA6B2"/>'
                        f'<rect x="{x+4}" y="82" width="10" height="5" rx="2" fill="{"#C8352E" if i % 2 else "#2A9D8F"}"/></g>')
        board = ('<rect x="300" y="128" width="128" height="96" rx="5" fill="#2B2F36"/><rect x="306" y="134" width="116" height="84" rx="3" fill="#353B44"/>'
                 '<text x="364" y="154" font-family="Inter" font-weight="800" font-size="12" fill="#F4F1EA" text-anchor="middle">SPECIALS</text>'
                 '<path d="M318 166 L404 166 M318 180 L392 180 M318 194 L408 194 M318 208 L384 208" stroke="#F4F1EA" stroke-width="2.5" opacity="0.55" stroke-linecap="round"/>'
                 '<circle cx="410" cy="180" r="4" fill="#F4A261"/>')
        lamp = '<path d="M232 0 L232 22" stroke="#5A626C" stroke-width="3"/><path d="M206 44 L216 22 L248 22 L258 44 Z" fill="#C8352E"/><ellipse cx="232" cy="45" rx="26" ry="4" fill="#FFD27A"/>'
        counter = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#7D858E"/><rect x="0" y="284" width="{PW}" height="10" rx="2" fill="#C9CFD5"/><rect x="0" y="294" width="{PW}" height="4" fill="#5C646C"/>'
                   '<rect x="18" y="268" width="96" height="18" rx="4" fill="#C9965E"/><rect x="18" y="268" width="96" height="5" rx="2" fill="#DDB07A"/>'
                   '<ellipse cx="54" cy="258" rx="22" ry="14" fill="#E9A23B"/><path d="M36 254 Q54 246 72 254" stroke="#C47F1E" stroke-width="2" fill="none"/><path d="M54 244 Q52 236 58 232" stroke="#5FA36B" stroke-width="3" fill="none" stroke-linecap="round"/>'
                   '<path d="M84 262 L110 252" stroke="#B8BEC5" stroke-width="5" stroke-linecap="round"/><path d="M76 265 L86 261" stroke="#2B2F36" stroke-width="6" stroke-linecap="round"/>'
                   '<rect x="342" y="240" width="70" height="46" rx="6" fill="#2B2F36" transform="rotate(-6 377 263)"/><rect x="347" y="245" width="60" height="36" rx="3" fill="#F4F8FA" transform="rotate(-6 377 263)"/>'
                   '<g transform="rotate(-6 377 263)"><rect x="353" y="251" width="26" height="4" rx="2" fill="#3D4652"/><rect x="353" y="260" width="44" height="3" rx="1.5" fill="#9AA6B2"/><rect x="353" y="268" width="36" height="3" rx="1.5" fill="#9AA6B2"/><rect x="385" y="250" width="16" height="7" rx="3" fill="#C8352E"/></g>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFD27A" stop-opacity="0.35"/><stop offset="1" stop-color="#FFD27A" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{tiles}<circle cx="232" cy="80" r="120" fill="url(#g)"/>
        {rail}{pans}{shelf}{tickets}{board}{lamp}{counter}'''
    if c["room"] == "home_studio":
        win = ('<rect x="18" y="40" width="140" height="150" rx="6" fill="#0F1E24"/>'
               '<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6B26B"/><stop offset="0.6" stop-color="#E9806E"/><stop offset="1" stop-color="#6A5A8C"/></linearGradient></defs>'
               '<rect x="26" y="48" width="124" height="134" rx="3" fill="url(#dusk)"/>'
               '<path d="M26 150 L48 132 L66 144 L92 120 L118 140 L150 124 L150 182 L26 182 Z" fill="#4B3F6B" opacity="0.8"/>'
               '<circle cx="118" cy="82" r="14" fill="#FFE3A3" opacity="0.9"/>'
               '<rect x="85" y="48" width="5" height="134" fill="#0F1E24"/><rect x="26" y="112" width="124" height="5" fill="#0F1E24"/>'
               '<rect x="12" y="188" width="152" height="9" rx="3" fill="#C9A77A"/>')
        plant = ('<path d="M44 188 L40 160 L72 160 L68 188 Z" fill="#D8734C"/>'
                 '<path d="M56 160 Q40 130 26 128 Q38 146 54 160 M56 160 Q58 124 70 108 Q68 136 60 160 M56 160 Q80 136 96 138 Q78 150 62 160" fill="#5FA36B"/>'
                 '<rect x="112" y="166" width="22" height="22" rx="4" fill="#F2E6CF"/><path d="M134 172 Q144 172 142 180 Q140 186 134 184" stroke="#F2E6CF" stroke-width="3" fill="none"/>')
        board = '<rect x="292" y="34" width="136" height="104" rx="5" fill="#C9A77A"/><rect x="298" y="40" width="124" height="92" rx="3" fill="#D9BC92"/>'
        board += ('<rect x="306" y="48" width="40" height="32" fill="#FFFFFF" transform="rotate(-5 326 64)"/><path d="M312 72 Q320 54 330 66 Q336 58 340 72" stroke="#3D5A80" stroke-width="2" fill="none" transform="rotate(-5 326 64)"/>'
                  '<rect x="354" y="46" width="34" height="34" fill="#F4C95D" transform="rotate(4 371 63)"/><path d="M360 56 L382 56 M360 63 L378 63 M360 70 L380 70" stroke="#6B5B2E" stroke-width="2" transform="rotate(4 371 63)"/>'
                  '<rect x="394" y="50" width="22" height="26" fill="#9FD3C7" transform="rotate(-3 405 63)"/>'
                  '<rect x="306" y="90" width="52" height="36" fill="#FFFFFF" transform="rotate(3 332 108)"/><circle cx="320" cy="106" r="7" fill="#E9806E" transform="rotate(3 332 108)"/><path d="M332 116 L348 98" stroke="#2B2F3A" stroke-width="2" transform="rotate(3 332 108)"/>'
                  '<rect x="368" y="90" width="48" height="36" fill="#F2E6CF" transform="rotate(-4 392 108)"/><path d="M374 100 L410 100 M374 108 L404 108 M374 116 L408 116" stroke="#8E7C64" stroke-width="2" transform="rotate(-4 392 108)"/>')
        board += ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{col}"/>' for x, y, col in [(326, 48, "#E0453A"), (371, 46, "#3D7DD8"), (405, 50, "#E0453A"), (332, 90, "#3D7DD8"), (392, 90, "#F4C95D")])
        cal = ('<rect x="330" y="154" width="92" height="84" rx="4" fill="#F7F3EA"/><rect x="330" y="154" width="92" height="18" rx="4" fill="#E9806E"/><rect x="330" y="166" width="92" height="6" fill="#E9806E"/>'
               + ''.join(f'<rect x="{336+i*12}" y="{178+j*12}" width="9" height="9" rx="1.5" fill="{"#5FA36B" if (i+j*7) in (3, 9, 16, 24) else "#DDD5C6"}"/>' for i in range(7) for j in range(5)))
        lamp = '<path d="M232 0 L232 26" stroke="#0F1E24" stroke-width="2"/><path d="M212 44 Q232 18 252 44 Z" fill="#F4C95D"/><ellipse cx="232" cy="45" rx="9" ry="3" fill="#FFF1C8"/>'
        laptop = ('<path d="M332 286 L344 246 L420 246 L412 286 Z" fill="#B8C0C8"/><path d="M337 282 L347 250 L415 250 L408 282 Z" fill="#26323A"/>'
                  '<rect x="352" y="258" width="32" height="4" rx="2" fill="#9FD3C7"/><rect x="350" y="267" width="44" height="3" rx="1.5" fill="#8A99A6"/><rect x="348" y="274" width="38" height="3" rx="1.5" fill="#8A99A6"/>'
                  '<circle cx="404" cy="258" r="4" fill="#F4C95D"/><rect x="324" y="284" width="96" height="6" rx="3" fill="#D3D9DE"/>')
        tablet = ('<rect x="22" y="262" width="84" height="26" rx="5" fill="#2B2F3A" transform="rotate(-4 64 275)"/><rect x="28" y="266" width="66" height="18" rx="2" fill="#3E4A55" transform="rotate(-4 64 275)"/>'
                  '<path d="M40 280 Q56 268 70 276 Q78 270 88 272" stroke="#F4C95D" stroke-width="2" fill="none" transform="rotate(-4 64 275)"/>'
                  '<path d="M100 286 L124 252" stroke="#E9EDF1" stroke-width="4" stroke-linecap="round"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE3A3" stop-opacity="0.35"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><circle cx="232" cy="60" r="140" fill="url(#g)"/>
        {win}{plant}{board}{cal}{lamp}
        <rect x="0" y="292" width="{PW}" height="348" fill="#7A5B3E"/><rect x="0" y="286" width="{PW}" height="8" fill="#9C7A55"/><rect x="0" y="294" width="{PW}" height="4" fill="#5A4230"/>
        {tablet}{laptop}'''
    if c["room"] == "workshop":
        board = '<rect x="10" y="30" width="150" height="190" rx="4" fill="#C9A77A"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#8E6E48"/>' for x in range(22, 156, 14) for y in range(42, 216, 14))
        tools = ('<path d="M34 60 L34 120" stroke="#E0453A" stroke-width="9" stroke-linecap="round"/><path d="M34 120 L34 158" stroke="#9AA3AD" stroke-width="3.5"/>'
                 '<path d="M58 60 L58 116" stroke="#F2C230" stroke-width="9" stroke-linecap="round"/><path d="M58 116 L58 150" stroke="#9AA3AD" stroke-width="3.5"/>'
                 '<path d="M90 62 L84 112 Q82 124 90 126 M108 62 L114 112 Q116 124 108 126" stroke="#E0453A" stroke-width="8" fill="none" stroke-linecap="round"/>'
                 '<path d="M90 126 L98 150 L108 126" stroke="#7D8690" stroke-width="5" fill="none" stroke-linejoin="round"/><circle cx="99" cy="130" r="3" fill="#5A626C"/>'
                 '<rect x="124" y="58" width="26" height="44" rx="5" fill="#F2C230"/><rect x="128" y="64" width="18" height="12" rx="2" fill="#2B3A2E"/>'
                 '<circle cx="132" cy="88" r="3" fill="#2B2F3A"/><circle cx="142" cy="88" r="3" fill="#E0453A"/><path d="M132 102 Q128 130 120 150 M142 102 Q146 130 152 150" stroke="#2B2F3A" stroke-width="2.5" fill="none"/>'
                 '<circle cx="48" cy="190" r="20" fill="none" stroke="#3D4652" stroke-width="7"/><circle cx="48" cy="190" r="8" fill="#C9A77A" stroke="#3D4652" stroke-width="3"/>'
                 '<rect x="88" y="172" width="58" height="36" rx="6" fill="#E9EDF1" stroke="#7D8690" stroke-width="2"/><path d="M96 184 L138 184 M96 194 L130 194" stroke="#9AA3AD" stroke-width="3" stroke-linecap="round"/>')
        def reel(cx, cy, col):
            return (f'<circle cx="{cx}" cy="{cy}" r="30" fill="#3D4652"/><circle cx="{cx}" cy="{cy}" r="25" fill="{col}"/>'
                    + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#000000" stroke-width="1" opacity="0.18"/>' for r in (21, 17, 13))
                    + f'<circle cx="{cx}" cy="{cy}" r="8" fill="#D7DCE2"/><circle cx="{cx}" cy="{cy}" r="3" fill="#3D4652"/>')
        shelf = ('<rect x="300" y="128" width="136" height="8" rx="2" fill="#7A5B3E"/>'
                 '<path d="M318 128 Q318 96 346 94 Q374 96 374 128 Z" fill="#F2C230"/><rect x="310" y="122" width="72" height="8" rx="4" fill="#E0B020"/><path d="M346 94 L346 126" stroke="#E0B020" stroke-width="5"/>'
                 '<rect x="392" y="96" width="34" height="32" rx="3" fill="#E07B39"/><rect x="392" y="104" width="34" height="6" fill="#BF6328"/>'
                 '<rect x="300" y="214" width="136" height="8" rx="2" fill="#7A5B3E"/>')
        van = ('<rect x="320" y="24" width="102" height="58" rx="4" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="2"/>'
               '<path d="M332 40 L370 40 M332 52 L362 52 M332 64 L374 64" stroke="#9AA3AD" stroke-width="3" stroke-linecap="round"/>'
               '<rect x="384" y="34" width="28" height="18" rx="3" fill="#F2C230"/><rect x="384" y="58" width="28" height="16" rx="3" fill="#56B4E9"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        {board}{tools}{van}{shelf}{reel(334, 182, "#E0453A")}{reel(398, 182, "#3D7DD8")}
        <rect x="0" y="292" width="{PW}" height="348" fill="#5A4632"/><rect x="0" y="284" width="{PW}" height="10" rx="2" fill="#9C7A55"/><rect x="0" y="294" width="{PW}" height="5" fill="#3F3022"/>
        <rect x="20" y="246" width="70" height="38" rx="6" fill="#E0453A"/><rect x="30" y="236" width="50" height="12" rx="5" fill="none" stroke="#2B2F3A" stroke-width="5"/><rect x="20" y="258" width="70" height="5" fill="#B8352C"/>
        <rect x="348" y="244" width="70" height="44" rx="6" fill="#2B2F3A" transform="rotate(-6 383 266)"/><rect x="353" y="249" width="60" height="34" rx="3" fill="#F4F8FA" transform="rotate(-6 383 266)"/>
        <g transform="rotate(-6 383 266)"><rect x="359" y="255" width="26" height="4" rx="2" fill="#3D4652"/><rect x="359" y="264" width="44" height="3" rx="1.5" fill="#9AA6B2"/><rect x="359" y="272" width="36" height="3" rx="1.5" fill="#9AA6B2"/><rect x="391" y="254" width="16" height="7" rx="3" fill="#F2C230"/></g>'''
    if c["room"] == "pharmacy":
        cols = ["#F2B63D", "#E07A5F", "#81B29A", "#3D85C6", "#F4F1DE", "#B388EB", "#56CCF2"]
        def shelf(x0, x1, ys, seed):
            out = ''
            for j, y in enumerate(ys):
                out += f'<rect x="{x0-4}" y="{y}" width="{x1-x0+8}" height="7" rx="2" fill="#B8977A"/>'
                x, k = x0, 0
                while True:
                    w = 14 + ((k * 7 + j * 5 + seed) % 4) * 5; h = 24 + ((k * 3 + j + seed) % 3) * 8
                    if x + w > x1: break
                    col = cols[(k + j * 2 + seed) % len(cols)]
                    out += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="2" fill="{col}"/><rect x="{x+3}" y="{y-h+6}" width="{w-6}" height="4" rx="1" fill="#FFFFFF" opacity="0.7"/>'
                    x += w + 3; k += 1
            return out
        cross = ('<rect x="20" y="22" width="78" height="78" rx="14" fill="#FFFFFF" opacity="0.9"/>'
                 '<path d="M47 32 L71 32 L71 49 L88 49 L88 73 L71 73 L71 90 L47 90 L47 73 L30 73 L30 49 L47 49 Z" fill="#2BA84A"/>')
        tablet = ('<rect x="338" y="250" width="72" height="44" rx="6" fill="#2B2F3A" transform="rotate(-8 374 272)"/>'
                  '<rect x="343" y="255" width="62" height="34" rx="3" fill="#F4F8F7" transform="rotate(-8 374 272)"/>'
                  '<g transform="rotate(-8 374 272)"><path d="M349 263 l3 3 l5 -6 M349 273 l3 3 l5 -6 M349 283 l3 3 l5 -6" stroke="#1F8A7A" stroke-width="2" fill="none"/>'
                  '<rect x="362" y="262" width="34" height="3" rx="1.5" fill="#9AA6B2"/><rect x="362" y="272" width="28" height="3" rx="1.5" fill="#9AA6B2"/><rect x="362" y="282" width="32" height="3" rx="1.5" fill="#9AA6B2"/></g>')
        basket = ('<rect x="22" y="258" width="76" height="34" rx="6" fill="#E9E2D6" stroke="#B8A890" stroke-width="2"/>'
                  '<rect x="30" y="246" width="18" height="16" rx="2" fill="#81B29A"/><rect x="52" y="242" width="16" height="20" rx="2" fill="#F4F1DE"/><rect x="72" y="248" width="18" height="14" rx="2" fill="#3D85C6"/>'
                  '<path d="M22 270 L98 270" stroke="#B8A890" stroke-width="1.5"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        {cross}
        <rect x="8" y="112" width="142" height="160" fill="#E2D2C0" opacity="0.6"/>{shelf(12, 146, [160, 214, 268], 1)}
        <rect x="292" y="14" width="146" height="258" fill="#E2D2C0" opacity="0.6"/>{shelf(296, 434, [74, 128, 182, 236], 4)}
        <rect x="0" y="292" width="{PW}" height="348" fill="#3F6F68"/><rect x="0" y="284" width="{PW}" height="12" rx="3" fill="#F2EEE6"/><rect x="0" y="296" width="{PW}" height="5" fill="#2E534D"/>
        {basket}{tablet}'''
    if c["room"] == "drafting_studio":
        bp = "#1F4E79"; ln = "#DCE9F5"
        plan = (f'<rect x="14" y="46" width="146" height="112" fill="{bp}"/>'
                f'<rect x="28" y="60" width="118" height="84" fill="none" stroke="{ln}" stroke-width="3"/>'
                f'<path d="M84 60 L84 102 M28 102 L70 102 M98 102 L146 102 M112 102 L112 144" stroke="{ln}" stroke-width="2.2" fill="none"/>'
                f'<path d="M70 102 A14 14 0 0 1 84 88" stroke="{ln}" stroke-width="1.4" fill="none"/>'
                f'<rect x="40" y="70" width="30" height="18" fill="none" stroke="{ln}" stroke-width="1.2" opacity="0.7"/><circle cx="128" cy="124" r="7" fill="none" stroke="{ln}" stroke-width="1.2" opacity="0.7"/>'
                f'<rect x="106" y="146" width="48" height="8" fill="{ln}" opacity="0.85"/>'
                f'<circle cx="22" cy="52" r="3.5" fill="#E05A47"/><circle cx="152" cy="52" r="3.5" fill="#E05A47"/>')
        elev = (f'<rect x="330" y="40" width="94" height="72" fill="#FBF8F1" transform="rotate(3 377 76)"/>'
                f'<g transform="rotate(3 377 76)"><path d="M344 100 L344 74 L366 58 L388 74 L388 100 Z M388 100 L388 80 L412 80 L412 100 Z" fill="none" stroke="#4A4F5A" stroke-width="2"/>'
                f'<rect x="352" y="82" width="10" height="12" fill="none" stroke="#4A4F5A" stroke-width="1.5"/><rect x="396" y="86" width="10" height="14" fill="#9DB7CF"/>'
                f'<path d="M338 101 L418 101" stroke="#4A4F5A" stroke-width="1.5"/><circle cx="377" cy="44" r="3.5" fill="#E05A47"/></g>')
        model = (f'<rect x="316" y="180" width="118" height="7" fill="#7A5B3E"/>'
                 f'<rect x="324" y="168" width="96" height="12" fill="#D9CBB2"/>'
                 f'<rect x="334" y="128" width="34" height="40" fill="#FFFFFF" stroke="#C8C2B8" stroke-width="1.5"/><rect x="368" y="144" width="40" height="24" fill="#F1EEE8" stroke="#C8C2B8" stroke-width="1.5"/>'
                 f'<path d="M334 128 L346 118 L380 118 L368 128 Z" fill="#E6E1D8" stroke="#C8C2B8" stroke-width="1.5"/>'
                 f'<path d="M340 138 L362 138 M340 148 L362 148 M340 158 L362 158" stroke="#C8C2B8" stroke-width="1.5"/>'
                 f'<circle cx="414" cy="158" r="8" fill="#7FA36B"/><rect x="413" y="162" width="2" height="6" fill="#6B4E36"/>')
        lamp = ('<path d="M150 0 L150 22" stroke="#2C2D33" stroke-width="2"/><path d="M128 40 Q150 16 172 40 Z" fill="#2C2D33"/><ellipse cx="150" cy="41" rx="10" ry="3" fill="#FFE7A8"/>')
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        {plan}{elev}{model}
        <rect x="18" y="190" width="40" height="70" rx="4" fill="#5C6470"/><rect x="24" y="166" width="9" height="40" rx="4" fill="#F4EFE4"/><rect x="36" y="160" width="9" height="46" rx="4" fill="#DCE9F5"/><rect x="47" y="172" width="8" height="34" rx="4" fill="#F4EFE4"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#8A6A4C"/><rect x="0" y="286" width="{PW}" height="8" fill="#5E4630"/>
        <path d="M66 284 L66 238 L112 284 Z M74 276 L74 258 L92 276 Z" fill="#9FD3C7" opacity="0.85" fill-rule="evenodd"/>
        <rect x="16" y="270" width="44" height="14" rx="7" fill="#F7F1E0"/><ellipse cx="60" cy="277" rx="4" ry="7" fill="#E4DCC6"/>
        <rect x="372" y="280" width="40" height="7" rx="3" fill="#2C2D33"/><path d="M392 280 L374 240 L404 214" stroke="#2C2D33" stroke-width="5" fill="none" stroke-linecap="round"/>
        <path d="M396 204 L424 222 L412 236 Z" fill="#2C2D33"/><path d="M412 236 L424 222" stroke="#FFE7A8" stroke-width="3"/>'''
    if c["room"] == "newsroom":
        clocks = ''
        for x, lab, ang in [(32, "NYC", 300), (78, "LDN", 60)]:
            import math
            hx, hy = x + 11 * math.sin(math.radians(ang)), 184 - 11 * math.cos(math.radians(ang))
            clocks += f'<circle cx="{x}" cy="184" r="17" fill="#F4F1DE" stroke="#0F141C" stroke-width="3"/><path d="M{x} 184 L{x} 172 M{x} 184 L{hx:.0f} {hy:.0f}" stroke="#0F141C" stroke-width="2.5" stroke-linecap="round"/><text x="{x}" y="216" font-family="Inter" font-weight="800" font-size="9" fill="#C9D2DE" text-anchor="middle">{lab}</text>'
        clips = ''
        for x, y, w, h, r in [(326, 70, 40, 50, -4), (374, 66, 42, 36, 3), (330, 132, 36, 44, 2), (378, 114, 38, 54, -3)]:
            lines = ''.join(f'<rect x="{x+5}" y="{y+12+k*7}" width="{w-10 if k % 2 == 0 else w-18}" height="3" rx="1" fill="#9AA6B2"/>' for k in range(int((h-16)/7)))
            clips += f'<g transform="rotate({r} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FBFAF5"/><rect x="{x+5}" y="{y+5}" width="{w-10}" height="4" rx="1" fill="#2B3A42"/>{lines}</g>'
        pins = [(346, 72), (395, 68), (348, 134), (397, 116)]
        string = '<path d="M346 72 L397 116 L348 134 L395 68" stroke="#E63946" stroke-width="1.8" fill="none"/>'
        pin_dots = ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#E63946"/>' for x, y in pins)
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="12" y="44" width="148" height="104" rx="6" fill="#0F141C"/><rect x="18" y="50" width="136" height="80" rx="3" fill="#24476B"/>
        <rect x="18" y="50" width="136" height="80" rx="3" fill="#3B6FA0" opacity="0.5"/><circle cx="118" cy="82" r="20" fill="#7FB3E0" opacity="0.5"/>
        <rect x="24" y="56" width="30" height="12" rx="2" fill="#E63946"/><text x="39" y="65.5" font-family="Inter" font-weight="800" font-size="8" fill="#FFFFFF" text-anchor="middle">LIVE</text>
        <rect x="18" y="104" width="136" height="16" fill="#F4F1DE"/><rect x="24" y="109" width="78" height="6" rx="2" fill="#1E2532"/>
        <rect x="18" y="120" width="136" height="10" fill="#E63946"/><rect x="24" y="123.5" width="40" height="3" rx="1" fill="#FFFFFF"/><rect x="70" y="123.5" width="30" height="3" rx="1" fill="#FFFFFF"/><rect x="106" y="123.5" width="42" height="3" rx="1" fill="#FFFFFF"/>
        <rect x="80" y="148" width="12" height="8" fill="#0F141C"/>{clocks}
        <rect x="312" y="54" width="118" height="140" rx="4" fill="#B98B5E" stroke="#6E4E31" stroke-width="5"/>{clips}{string}{pin_dots}
        <rect x="0" y="292" width="{PW}" height="348" fill="#5A4636"/><rect x="0" y="286" width="{PW}" height="8" fill="#3B2C21"/>
        <path d="M20 286 L32 246 L104 246 L96 286 Z" fill="#2B3A42"/><path d="M28 280 L38 252 L98 252 L92 280 Z" fill="#7FB3E0" opacity="0.7"/><rect x="14" y="284" width="96" height="5" rx="2" fill="#1B232B"/>
        
        <rect x="336" y="262" width="56" height="24" rx="2" fill="#FBF3C2" transform="rotate(-6 364 274)"/><path d="M342 266 L384 262 M342 273 L380 269 M343 280 L372 277" stroke="#9AA6B2" stroke-width="2" transform="rotate(-6 364 274)"/>
        <path d="M352 284 L396 252" stroke="#2B3A42" stroke-width="4" stroke-linecap="round"/>
        <rect x="402" y="246" width="20" height="40" rx="5" fill="#1B232B"/><circle cx="412" cy="258" r="5" fill="#56707A"/><circle cx="412" cy="276" r="3" fill="#E63946"/>'''
    if c["room"] == "support_desk":
        cols = [("NEW", 22, "#E76F51", 3), ("OPEN", 66, "#FFC857", 2), ("SOLVED", 110, "#2A9D8F", 3)]
        board = ''
        for name, x, col, n in cols:
            board += f'<text x="{x+19}" y="76" font-family="Inter" font-weight="800" font-size="9" fill="#2B3A42" text-anchor="middle">{name}</text>'
            for k in range(n):
                y = 84 + k * 32
                board += f'<rect x="{x}" y="{y}" width="38" height="26" rx="3" fill="#FFFFFF" stroke="#C9D6D2" stroke-width="1.5"/><rect x="{x}" y="{y}" width="5" height="26" rx="2" fill="{col}"/><rect x="{x+9}" y="{y+6}" width="24" height="4" rx="2" fill="#2B3A42" opacity="0.6"/><rect x="{x+9}" y="{y+15}" width="16" height="4" rx="2" fill="#9AA6B2"/>'
        board += '<path d="M120 200 L124 205 L132 196" stroke="#2A9D8F" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="12" y="56" width="148" height="160" rx="6" fill="#F7FBFA" stroke="#56707A" stroke-width="3"/>
        <path d="M60 64 L60 210 M104 64 L104 210" stroke="#C9D6D2" stroke-width="2"/>{board}
        <path d="M326 64 L414 64 Q424 64 424 74 L424 116 Q424 126 414 126 L360 126 L344 142 L346 126 L326 126 Q316 126 316 116 L316 74 Q316 64 326 64 Z" fill="{c["outfit"]}"/>
        <circle cx="348" cy="95" r="6" fill="#FFFFFF"/><circle cx="370" cy="95" r="6" fill="#FFFFFF"/><circle cx="392" cy="95" r="6" fill="#FFFFFF"/>
        <path d="M344 152 L404 152 Q414 152 414 162 L414 192 Q414 202 404 202 L394 202 L396 216 L380 202 L344 202 Q334 202 334 192 L334 162 Q334 152 344 152 Z" fill="{c["accent"]}"/>
        <path d="M374 166 Q368 158 362 164 Q358 170 374 184 Q390 170 386 164 Q380 158 374 166 Z" fill="#E76F51"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#56707A"/><rect x="0" y="286" width="{PW}" height="8" fill="#3A4E57"/>
        <rect x="16" y="214" width="90" height="62" rx="5" fill="#1E2838"/><rect x="21" y="219" width="80" height="50" rx="2" fill="#F7FBFA"/>
        <rect x="26" y="225" width="40" height="9" rx="4" fill="#DCE6EA"/><rect x="54" y="238" width="42" height="9" rx="4" fill="{c["outfit"]}"/><rect x="26" y="251" width="34" height="9" rx="4" fill="#DCE6EA"/>
        <rect x="54" y="276" width="14" height="10" fill="#1E2838"/><rect x="42" y="282" width="38" height="6" rx="2" fill="#1E2838"/>
        <rect x="360" y="258" width="28" height="30" rx="4" fill="{c["accent"]}"/><path d="M388 265 Q400 265 400 273 Q400 281 388 281" stroke="{c["accent"]}" stroke-width="4" fill="none"/>
        <path d="M368 252 Q372 244 368 236 M378 252 Q382 244 378 236" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.8" stroke-linecap="round"/>
        <path d="M408 288 L404 268 L428 268 L424 288 Z" fill="#E76F51"/><ellipse cx="416" cy="262" rx="9" ry="7" fill="#5FAF5A"/><ellipse cx="408" cy="256" rx="6" ry="5" fill="#4E9F6A"/><ellipse cx="423" cy="255" rx="6" ry="5" fill="#4E9F6A"/>'''
    if c["room"] == "lab":
        pts = [(36, 160), (48, 150), (58, 152), (66, 138), (78, 132), (88, 128), (96, 116), (108, 110), (118, 100), (128, 96), (52, 140), (100, 124), (72, 146), (122, 112)]
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{"#E76F51" if i % 4 == 0 else "#3A7CA5"}"/>' for i, (x, y) in enumerate(pts))
        flasks = ''
        for x, col, h in [(326, "#2EC4B6", 30), (360, "#F2B63D", 22), (394, "#E76F51", 26)]:
            flasks += f'<path d="M{x+8} 96 L{x+8} 114 L{x-4} 140 Q{x-6} 146 {x} 146 L{x+24} 146 Q{x+30} 146 {x+28} 140 L{x+16} 114 L{x+16} 96 Z" fill="#FFFFFF" opacity="0.85" stroke="#56707A" stroke-width="2"/>'
            flasks += f'<path d="M{x-1} {146-h*0.55:.0f} L{x+25} {146-h*0.55:.0f} L{x+28} 140 Q{x+30} 146 {x+24} 146 L{x} 146 Q{x-6} 146 {x-4} 140 Z" fill="{col}"/>'
        journals = ''.join(f'<rect x="{x}" y="{196-h}" width="{w}" height="{h}" rx="2" fill="{col}"/>' for x, w, h, col in [(322, 14, 40, "#3A7CA5"), (338, 12, 46, "#3B5B4A"), (352, 16, 38, "#C8553D"), (370, 12, 44, "#F2B63D"), (384, 14, 40, "#56707A")])
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="16" y="52" width="136" height="146" rx="6" fill="#FFFFFF" stroke="#56707A" stroke-width="3"/>
        <path d="M30 70 L30 176 L142 176" stroke="#2B3A42" stroke-width="2.5" fill="none"/>
        <path d="M32 166 L140 92" stroke="#E76F51" stroke-width="2.5" stroke-dasharray="6 4"/>{dots}
        <rect x="30" y="184" width="50" height="5" rx="2" fill="#2B3A42" opacity="0.5"/>
        <rect x="312" y="146" width="116" height="7" rx="2" fill="#56707A"/>{flasks}
        <rect x="312" y="196" width="116" height="7" rx="2" fill="#56707A"/>{journals}
        <path d="M404 196 L418 160" stroke="#3A7CA5" stroke-width="9" stroke-linecap="round"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#3E4E56"/><rect x="0" y="286" width="{PW}" height="8" fill="#26323A"/>
        <rect x="18" y="270" width="70" height="8" rx="1" fill="#FFFFFF"/><rect x="22" y="262" width="66" height="8" rx="1" fill="#F4F1DE"/><rect x="16" y="278" width="74" height="8" rx="1" fill="#FFFFFF"/>
        <rect x="30" y="250" width="44" height="12" rx="2" fill="#3B5B4A" transform="rotate(-4 52 256)"/>
        <rect x="104" y="258" width="18" height="28" rx="3" fill="#FFFFFF" opacity="0.85" stroke="#56707A" stroke-width="1.5"/><rect x="106" y="272" width="14" height="12" rx="2" fill="#7EC8E3"/>
        <rect x="350" y="276" width="56" height="10" rx="3" fill="#2B3A42"/><path d="M394 276 L394 222 Q394 214 386 214" stroke="#2B3A42" stroke-width="10" fill="none" stroke-linecap="round"/>
        <rect x="360" y="206" width="14" height="40" rx="4" fill="#E6ECF1" stroke="#2B3A42" stroke-width="3" transform="rotate(-20 367 226)"/>
        <rect x="356" y="252" width="34" height="6" rx="2" fill="#2B3A42"/><circle cx="398" cy="244" r="6" fill="#56707A"/>
        <path d="M366 248 L368 262" stroke="#2B3A42" stroke-width="4"/>'''
    if c["room"] == "open_house":
        keys = ''.join(f'<circle cx="{x}" cy="212" r="3.5" fill="#6A5242"/><path d="M{x} 214 L{x} 224" stroke="#8A8F98" stroke-width="2"/><circle cx="{x}" cy="230" r="6.5" fill="none" stroke="{col}" stroke-width="3.5"/><path d="M{x} 237 L{x} 256 M{x} 248 L{x+5} 248 M{x} 254 L{x+5} 254" stroke="{col}" stroke-width="3.5" stroke-linecap="round"/>' for x, col in [(372, "#E0A526"), (394, "#9AA6B2"), (416, "#E0A526")])
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD3F2"/><stop offset="1" stop-color="#DDF1FB"/></linearGradient><clipPath id="win"><rect x="18" y="50" width="134" height="150" rx="4"/></clipPath></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="12" y="44" width="146" height="162" rx="7" fill="#FFFFFF" stroke="#8C6E5A" stroke-width="3"/>
        <g clip-path="url(#win)"><rect x="18" y="50" width="134" height="150" fill="url(#sky)"/>
        <ellipse cx="50" cy="78" rx="20" ry="8" fill="#FFFFFF" opacity="0.9"/><ellipse cx="66" cy="72" rx="14" ry="8" fill="#FFFFFF" opacity="0.9"/>
        <path d="M18 172 Q70 150 152 166 L152 200 L18 200 Z" fill="#7FBF6A"/>
        <rect x="34" y="128" width="54" height="44" fill="#F6EBD8"/><path d="M28 130 L61 104 L94 130 Z" fill="#C4563E"/><rect x="54" y="148" width="14" height="24" rx="2" fill="#5B3A8C"/><rect x="40" y="138" width="10" height="10" fill="#9FD3F2" stroke="#8C6E5A" stroke-width="1.5"/><rect x="72" y="138" width="10" height="10" fill="#9FD3F2" stroke="#8C6E5A" stroke-width="1.5"/>
        <g transform="translate(-4,8)"><rect x="118" y="118" width="5" height="76" fill="#6A5242"/><rect x="100" y="120" width="23" height="4" fill="#6A5242"/>
        <rect x="98" y="126" width="40" height="30" rx="3" fill="#C4563E"/><text x="118" y="139" font-family="Inter" font-weight="800" font-size="9" fill="#FFFFFF" text-anchor="middle">FOR</text><text x="118" y="151" font-family="Inter" font-weight="800" font-size="9" fill="#FFFFFF" text-anchor="middle">SALE</text></g></g>
        <path d="M85 50 L85 200 M18 122 L152 122" stroke="#FFFFFF" stroke-width="5"/>
        <rect x="6" y="204" width="158" height="9" rx="3" fill="#FFFFFF" stroke="#8C6E5A" stroke-width="2.5"/>
        <rect x="316" y="48" width="110" height="132" rx="5" fill="#FFFFFF" stroke="#8C6E5A" stroke-width="3"/>
        <path d="M330 64 L412 64 L412 164 L330 164 Z M330 108 L366 108 M378 108 L412 108 M372 64 L372 96 M372 120 L372 164 M330 138 L350 138" stroke="#3D3552" stroke-width="3" fill="none" stroke-linejoin="round"/>
        <path d="M350 138 A14 14 0 0 1 364 152" stroke="{c["accent"]}" stroke-width="2.5" fill="none"/><rect x="338" y="72" width="22" height="14" rx="2" fill="#DCD3E4"/><rect x="384" y="130" width="20" height="26" rx="2" fill="#CFE6D2"/><circle cx="392" cy="84" r="8" fill="#F6D9A8"/>
        <rect x="358" y="204" width="72" height="10" rx="4" fill="#8C6E5A"/>{keys}
        <rect x="0" y="292" width="{PW}" height="348" fill="#B98A5E"/><rect x="0" y="288" width="{PW}" height="8" fill="#8C6440"/>
        <path d="M14 288 L26 240 L68 240 L80 288 Z" fill="#FFFFFF" stroke="#8C6E5A" stroke-width="2.5" stroke-linejoin="round"/><text x="47" y="261" font-family="Inter" font-weight="800" font-size="11" fill="{c["outfit"]}" text-anchor="middle">OPEN</text><text x="47" y="277" font-family="Inter" font-weight="800" font-size="11" fill="#C4563E" text-anchor="middle">HOUSE</text>
        <rect x="366" y="272" width="64" height="16" rx="2" fill="#FFFFFF" stroke="#8C6E5A" stroke-width="2"/><rect x="370" y="262" width="58" height="10" rx="2" fill="{c["accent"]}"/><rect x="374" y="277" width="28" height="4" rx="2" fill="#3D3552" opacity="0.5"/>'''
    if c["room"] == "people_office":
        nodes = [(84, 70, "#2B7A78"), (46, 118, "#E9735A"), (84, 118, "#F6D365"), (122, 118, "#7B6BB0"), (32, 166, "#7B6BB0"), (60, 166, "#2B7A78"), (108, 166, "#E9735A"), (136, 166, "#2B7A78")]
        lines = '<path d="M84 70 L84 94 M46 94 L122 94 M46 94 L46 118 M84 94 L84 118 M122 94 L122 118 M46 118 L46 142 M32 142 L60 142 M32 142 L32 166 M60 142 L60 166 M122 118 L122 142 M108 142 L136 142 M108 142 L108 166 M136 142 L136 166" stroke="#5A4E66" stroke-width="2.5" fill="none"/>'
        people = ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{col}"/><circle cx="{x}" cy="{y-3}" r="4" fill="#FFFFFF" opacity="0.9"/><path d="M{x-6} {y+7} Q{x} {y} {x+6} {y+7}" fill="#FFFFFF" opacity="0.9"/>' for x, y, col in nodes)
        cal = ''.join(f'<rect x="{332+(i%4)*21}" y="{116+(i//4)*16}" width="16" height="11" rx="2" fill="{["#F6D365","#DCD3E4","#E9735A","#DCD3E4"][i%4] if i in (2, 5, 11) else "#DCD3E4"}"/>' for i in range(12))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="14" y="50" width="142" height="138" rx="6" fill="#FFFFFF" stroke="#5A4E66" stroke-width="3"/>
        {lines}{people}
        <rect x="316" y="52" width="108" height="150" rx="6" fill="#FFFFFF" stroke="#5A4E66" stroke-width="3"/>
        <rect x="316" y="52" width="108" height="36" rx="6" fill="#2B7A78"/><rect x="316" y="76" width="108" height="12" fill="#2B7A78"/>
        <text x="370" y="76" font-family="Inter" font-weight="800" font-size="15" fill="#FFFFFF" text-anchor="middle">WELCOME</text>
        <rect x="332" y="98" width="56" height="7" rx="3" fill="#5A4E66" opacity="0.6"/>{cal}
        <path d="M338 178 L346 186 L360 172" stroke="#2B7A78" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="366" y="176" width="44" height="6" rx="3" fill="#5A4E66" opacity="0.45"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#8C6E5A"/><rect x="0" y="288" width="{PW}" height="8" fill="#6A5242"/>
        <rect x="20" y="262" width="62" height="10" rx="2" fill="#E9735A"/><rect x="24" y="252" width="56" height="10" rx="2" fill="#F6D365"/><rect x="18" y="272" width="66" height="16" rx="2" fill="#7B6BB0"/>
        <rect x="26" y="276" width="20" height="4" rx="2" fill="#FFFFFF" opacity="0.7"/>
        <path d="M104 288 L100 262 L132 262 L128 288 Z" fill="#2B7A78"/><path d="M116 262 Q104 236 110 222 Q120 240 118 262 Z" fill="#4E9F6A"/><path d="M118 262 Q126 234 142 228 Q136 250 122 262 Z" fill="#5FAF5A"/><path d="M112 262 Q96 248 94 236 Q108 244 116 262 Z" fill="#5FAF5A"/>
        <rect x="352" y="256" width="28" height="32" rx="4" fill="#F1EAF4" stroke="#7B6BB0" stroke-width="2"/><path d="M380 264 Q392 264 392 273 Q392 282 380 282" stroke="#7B6BB0" stroke-width="4" fill="none"/>
        <path d="M361 266 Q366 262 371 266 Q371 272 366 276 Q361 272 361 266 Z" fill="#E9735A"/>
        <path d="M360 250 Q364 242 360 234 M370 250 Q374 242 370 234" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.7" stroke-linecap="round"/>'''
    if c["room"] == "sales_floor":
        cols = [("#7A8CA8", 3), ("#3D7BD9", 3), ("#F2B63D", 2), ("#2EAD6B", 2)]
        board = ''.join(f'<rect x="{28+i*31}" y="80" width="27" height="6" rx="3" fill="{col}"/>' + ''.join(f'<rect x="{28+i*31}" y="{92+j*26}" width="27" height="21" rx="3" fill="#FFFFFF" stroke="{col}" stroke-width="2"/><rect x="{32+i*31}" y="{98+j*26}" width="17" height="3" rx="1.5" fill="#55657E"/><rect x="{32+i*31}" y="{104+j*26}" width="11" height="3" rx="1.5" fill="#9AA6B8"/>' for j in range(n)) for i, (col, n) in enumerate(cols))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ED2F0"/><stop offset="1" stop-color="#E8F3FA"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="18" y="54" width="140" height="160" rx="6" fill="#FFFFFF" stroke="#2B3A52" stroke-width="3"/>
        <rect x="28" y="62" width="70" height="8" rx="4" fill="#2B3A52" opacity="0.75"/>{board}
        <rect x="312" y="54" width="110" height="122" rx="6" fill="#2B3A52"/><rect x="319" y="61" width="96" height="108" rx="3" fill="url(#sky)"/>
        <rect x="326" y="118" width="18" height="51" fill="#8FA9C8"/><rect x="348" y="98" width="22" height="71" fill="#6F8DB3"/><rect x="374" y="128" width="16" height="41" fill="#8FA9C8"/><rect x="394" y="108" width="18" height="61" fill="#6F8DB3"/>
        <rect x="365" y="61" width="4" height="108" fill="#2B3A52"/>
        <rect x="352" y="188" width="58" height="8" rx="3" fill="#6B4A32"/><rect x="378" y="180" width="6" height="14" fill="#6B4A32"/>
        <path d="M366 214 Q366 196 381 196 Q396 196 396 214 L400 222 L362 222 Z" fill="#E2B13C" stroke="#B8891F" stroke-width="2"/><circle cx="381" cy="226" r="4" fill="#B8891F"/>
        <path d="M381 196 L381 192" stroke="#6B4A32" stroke-width="4"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#5D6B80"/><rect x="0" y="288" width="{PW}" height="8" fill="#3F4A5A"/>
        <rect x="24" y="252" width="76" height="40" rx="4" fill="#2B3A52"/><rect x="29" y="256" width="66" height="30" rx="2" fill="#DDE7F2"/>
        <path d="M34 280 L48 270 L60 274 L74 262 L88 266" stroke="{c["accent"]}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="14" y="288" width="96" height="5" rx="2" fill="#1E2838"/>
        
        <rect x="350" y="252" width="30" height="36" rx="4" fill="{c["accent"]}"/><path d="M380 262 Q394 262 394 272 Q394 282 380 282" stroke="{c["accent"]}" stroke-width="5" fill="none"/>
        <path d="M358 246 Q362 238 358 230 M368 246 Q372 238 368 230" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.7" stroke-linecap="round"/>'''
    if c["room"] == "design_studio":
        wheel = ''.join(f'<path d="M370 120 L{370+44*__import__("math").cos(__import__("math").radians(i*30)):.1f} {120+44*__import__("math").sin(__import__("math").radians(i*30)):.1f} A44 44 0 0 1 {370+44*__import__("math").cos(__import__("math").radians(i*30+30)):.1f} {120+44*__import__("math").sin(__import__("math").radians(i*30+30)):.1f} Z" fill="{["#E5484D","#F06A3B","#F5A524","#F2D03B","#A3D04C","#46B86A","#2EC4B6","#3AA0E0","#3D6FE0","#7B5CE0","#B04FD0","#E0499B"][i]}"/>' for i in range(12))
        cards = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}" transform="rotate({r} {x+w/2} {y+h/2})"/>' for x, y, w, h, col, r in [(30, 66, 52, 40, "#7B5CE0", -4), (90, 62, 44, 56, "#F28C6B", 3), (34, 116, 40, 40, "#2EC4B6", 2), (82, 126, 58, 34, "#1B1B2F", -2), (40, 166, 96, 18, "#E4B33C", 1)])
        pins = ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#C8553D"/>' for x, y in [(56, 64), (112, 60), (54, 114), (111, 124), (88, 164)])
        sw = ''.join(f'<rect x="{336+i*16}" y="178" width="12" height="12" rx="2" fill="{col}"/>' for i, col in enumerate(["#7B5CE0", "#E4B33C", "#2EC4B6", "#F28C6B", "#1B1B2F"]))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="18" y="52" width="134" height="144" rx="4" fill="#C9A77C" stroke="#9C7B53" stroke-width="3"/>
        {cards}{pins}
        <circle cx="370" cy="120" r="50" fill="#FFFFFF"/>{wheel}<circle cx="370" cy="120" r="16" fill="#FFFFFF"/>
        {sw}
        <rect x="0" y="292" width="{PW}" height="348" fill="#E9E2D6"/><rect x="0" y="288" width="{PW}" height="8" fill="#BFB5A4"/>
        <path d="M44 288 L60 236 L52 228" stroke="#2B2B33" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M60 236 L92 206" stroke="#2B2B33" stroke-width="5" stroke-linecap="round"/>
        <path d="M84 196 L112 214 L100 226 Z" fill="#7B5CE0"/><circle cx="60" cy="236" r="5" fill="#2B2B33"/>
        <rect x="30" y="284" width="36" height="6" rx="3" fill="#2B2B33"/>
        <rect x="334" y="262" width="80" height="26" rx="4" fill="#2B2B33"/><rect x="340" y="266" width="68" height="18" rx="2" fill="#3C3C48"/>
        <path d="M372 262 L404 222" stroke="#2B2B33" stroke-width="4" stroke-linecap="round"/><path d="M404 222 L408 216" stroke="#7B5CE0" stroke-width="4" stroke-linecap="round"/>
        <rect x="300" y="268" width="22" height="20" rx="3" fill="#F28C6B"/>
        <path d="M304 268 L300 240 M311 268 L314 236 M317 268 L324 244" stroke="#2B2B33" stroke-width="3" stroke-linecap="round"/>'''
    if c["room"] == "ledger_office":
        bars = ''.join(f'<rect x="{36+i*22}" y="{170-h}" width="14" height="{h}" rx="2" fill="{col}"/>' for i, (h, col) in enumerate([(44, "#2F5D50"), (62, "#2F5D50"), (52, "#2F5D50"), (78, "#E9A23B"), (70, "#2F5D50")]))
        cal = ''.join(f'<rect x="{326+(i%5)*18}" y="{100+(i//5)*16}" width="13" height="11" rx="2" fill="{"#E9A23B" if i == 19 else "#DCE3D6"}"/>' for i in range(20))
        binders = ''.join(f'<rect x="{x}" y="{y}" width="20" height="{h}" rx="2" fill="{col}"/><rect x="{x+4}" y="{y+10}" width="12" height="8" rx="1" fill="#FFFFFF" opacity="0.8"/>' for x, y, h, col in [(28, 226, 62, "#2F5D50"), (50, 232, 56, "#C8553D"), (72, 222, 66, "#3D5A80"), (94, 230, 58, "#E9A23B")])
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="20" y="62" width="128" height="126" rx="6" fill="#FFFFFF" stroke="#4A5A48" stroke-width="3"/>
        <rect x="32" y="74" width="60" height="7" rx="3" fill="#4A5A48" opacity="0.7"/>
        <path d="M30 172 L140 172" stroke="#4A5A48" stroke-width="2"/>{bars}
        <path d="M42 120 L64 104 L86 112 L108 86 L130 94" stroke="#C8553D" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="316" y="58" width="104" height="138" rx="6" fill="#FFFFFF" stroke="#4A5A48" stroke-width="3"/>
        <rect x="316" y="58" width="104" height="30" rx="6" fill="#2F5D50"/><rect x="316" y="78" width="104" height="10" fill="#2F5D50"/>
        <rect x="340" y="68" width="56" height="8" rx="4" fill="#FFFFFF" opacity="0.85"/>{cal}
        <circle cx="398" cy="165" r="11" fill="none" stroke="#C8553D" stroke-width="3"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#6B5444"/><rect x="0" y="288" width="{PW}" height="8" fill="#4E3C31"/>
        {binders}
        <rect x="350" y="250" width="58" height="40" rx="5" fill="#3B3F4C"/><rect x="356" y="255" width="46" height="10" rx="2" fill="#B9D3A8"/>
        {''.join(f'<rect x="{357+(i%4)*11}" y="{269+(i//4)*7}" width="8" height="5" rx="1.5" fill="{"#E9A23B" if i % 4 == 3 else "#DCE3D6"}"/>' for i in range(12))}
        <path d="M362 250 L362 218 Q370 208 384 214 L392 250" fill="#FFFFFF" stroke="#C9CED6" stroke-width="1.5"/>
        <path d="M368 226 L384 226 M368 234 L386 234 M368 242 L382 242" stroke="#9AA6B2" stroke-width="2"/>'''
    if c["room"] == "agency":
        sw = ''.join(f'<rect x="{30+i*24}" y="72" width="20" height="30" rx="3" fill="{col}"/>' for i, col in enumerate(["#FF6B6B", "#FFB84C", "#2EC4B6", "#3D5A80", "#1B1B2F"]))
        notes = ''.join(f'<rect x="{x}" y="{y}" width="30" height="30" rx="2" fill="{col}" transform="rotate({r} {x+15} {y+15})"/><rect x="{x+5}" y="{y+9}" width="18" height="3" rx="1.5" fill="#1B1B2F" opacity="0.45" transform="rotate({r} {x+15} {y+15})"/><rect x="{x+5}" y="{y+16}" width="12" height="3" rx="1.5" fill="#1B1B2F" opacity="0.45" transform="rotate({r} {x+15} {y+15})"/>'
                        for x, y, col, r in [(32, 120, "#FFE066", -6), (70, 124, "#FF9F9F", 4), (108, 118, "#9FE2D6", -3), (48, 164, "#B9C8FF", 5), (90, 166, "#FFE066", -4)])
        funnel = ''.join(f'<path d="M{330+i*10} {70+i*30} L{410-i*10} {70+i*30} L{404-i*10} {96+i*30} L{336+i*10} {96+i*30} Z" fill="{col}"/>' for i, col in enumerate(["#FF6B6B", "#FFB84C", "#2EC4B6", "#3D5A80"]))
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="18" y="52" width="136" height="160" rx="6" fill="#FFFFFF" stroke="#1B1B2F" stroke-width="3"/>
        {sw}{notes}
        <rect x="316" y="52" width="108" height="150" rx="6" fill="#1B1B2F"/>
        {funnel}
        <rect x="336" y="190" width="68" height="4" rx="2" fill="#FFFFFF" opacity="0.4"/>
        <rect x="0" y="292" width="{PW}" height="348" fill="#3D2C2E"/><rect x="0" y="288" width="{PW}" height="8" fill="#2A1E20"/>
        <path d="M30 288 L36 252 L74 252 L80 288 Z" fill="#2EC4B6"/><path d="M48 252 Q38 222 46 206 Q56 226 54 252 Z" fill="#4E9F6A"/><path d="M54 252 Q62 220 78 214 Q72 238 58 252 Z" fill="#5FAF5A"/><path d="M50 252 Q30 236 28 222 Q44 232 52 252 Z" fill="#5FAF5A"/>
        <path d="M352 286 L352 262 L396 248 L396 286 Z" fill="#FF6B6B"/><rect x="396" y="244" width="10" height="46" rx="4" fill="#FF6B6B"/><rect x="340" y="262" width="14" height="22" rx="3" fill="#E85555"/>
        <path d="M412 252 Q422 246 426 236 M412 266 L428 266 M412 280 Q422 286 426 296" stroke="#FF6B6B" stroke-width="3" fill="none" stroke-linecap="round"/>'''
    if c["room"] == "ward":
        import math
        ticks = ''.join(f'<path d="M{368+30*math.sin(math.radians(a)):.1f} {78-30*math.cos(math.radians(a)):.1f} L{368+25*math.sin(math.radians(a)):.1f} {78-25*math.cos(math.radians(a)):.1f}" stroke="#1B2A4A" stroke-width="{3 if a % 90 == 0 else 1.6}" stroke-linecap="round"/>' for a in range(0, 360, 30))
        rows = ''.join(f'<circle cx="{38}" cy="{y}" r="5" fill="{col}"/><rect x="50" y="{y-3}" width="{w}" height="6" rx="3" fill="#5A6380" opacity="0.75"/>' for y, col, w in [(110, "#E76F51", 70), (130, "#2A9D8F", 54), (150, "#F2B63D", 78), (170, "#8E7CC3", 46)])
        return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="0" y="244" width="{PW}" height="14" fill="#9AA3C2" opacity="0.6"/><rect x="0" y="250" width="{PW}" height="3" fill="#FFFFFF" opacity="0.7"/>
        <rect x="16" y="54" width="132" height="140" rx="6" fill="#B9C0D4"/><rect x="22" y="60" width="120" height="128" rx="3" fill="#FFFFFF"/>
        <rect x="30" y="72" width="70" height="9" rx="3" fill="{c["outfit"]}"/><rect x="104" y="72" width="30" height="9" rx="3" fill="#C3C9E0"/>
        <path d="M30 92 L134 92" stroke="#C3C9E0" stroke-width="2"/>{rows}
        <rect x="40" y="190" width="40" height="5" rx="2" fill="#56CCF2"/><rect x="88" y="190" width="28" height="5" rx="2" fill="#E76F51"/>
        <circle cx="368" cy="78" r="38" fill="#1B2A4A"/><circle cx="368" cy="78" r="33" fill="#FFFFFF"/>{ticks}
        <path d="M368 78 L368 56 M368 78 L384 86" stroke="#1B2A4A" stroke-width="4" stroke-linecap="round"/><path d="M368 78 L352 102" stroke="#E76F51" stroke-width="2" stroke-linecap="round"/><circle cx="368" cy="78" r="3.5" fill="#1B2A4A"/>
        <rect x="408" y="150" width="6" height="320" fill="#9AA6B2"/><path d="M392 150 L430 150" stroke="#9AA6B2" stroke-width="5" stroke-linecap="round"/>
        <path d="M398 152 L398 160 M424 152 L424 160" stroke="#9AA6B2" stroke-width="3"/>
        <rect x="388" y="160" width="22" height="40" rx="8" fill="#DFF3FB" stroke="#7FB8D0" stroke-width="2"/><rect x="392" y="178" width="14" height="18" rx="5" fill="#9ED6EE"/>
        <path d="M399 200 L399 214 Q399 230 410 236" stroke="#7FB8D0" stroke-width="2.5" fill="none"/>
        <rect x="318" y="150" width="54" height="70" rx="6" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="2"/><rect x="328" y="160" width="34" height="22" rx="3" fill="#2A9D8F" opacity="0.85"/>
        <path d="M345 182 L345 196" stroke="#9AA6B2" stroke-width="5"/><rect x="336" y="196" width="18" height="10" rx="3" fill="#9AA6B2"/><circle cx="345" cy="214" r="2.5" fill="#2A9D8F"/>
        <rect x="0" y="300" width="{PW}" height="340" fill="#DCE0EE"/><rect x="0" y="296" width="{PW}" height="8" fill="#A8B0CC"/>
        <rect x="14" y="262" width="78" height="34" rx="4" fill="#FFFFFF" stroke="#A8B0CC" stroke-width="2"/><rect x="22" y="270" width="40" height="5" rx="2" fill="#5A6380"/><rect x="22" y="281" width="56" height="5" rx="2" fill="#A8B0CC"/>
        <rect x="352" y="270" width="22" height="26" rx="5" fill="#E76F51"/><rect x="355" y="262" width="16" height="9" rx="2" fill="#F4F1DE"/>"""
    if c["room"] == "law_office":
        cols = ["#7A2E2E", "#2F5446", "#5A3A22", "#7A2E2E", "#2B3A5C", "#5A3A22", "#2F5446"]
        books = ''
        for side, x0 in (("l", 10), ("r", 316)):
            for shelf_y in (118, 216):
                x = x0
                for i in range(7):
                    w = 14 + (i * 5 + shelf_y + x0) % 6
                    h = 66 + (i * 11 + shelf_y) % 14
                    col = cols[(i + shelf_y // 98 + (x0 > 100)) % len(cols)]
                    books += f'<rect x="{x}" y="{shelf_y-h}" width="{w}" height="{h}" rx="2" fill="{col}"/>'
                    books += f'<rect x="{x}" y="{shelf_y-h+10}" width="{w}" height="3" fill="#C9A227" opacity="0.8"/><rect x="{x}" y="{shelf_y-14}" width="{w}" height="3" fill="#C9A227" opacity="0.8"/>'
                    x += w + 2
                    if x > x0 + 104: break
                books += f'<rect x="{x0-6}" y="{shelf_y}" width="124" height="9" rx="2" fill="#2A1A12"/>'
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE7A3" stop-opacity="0.55"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="0" y="0" width="134" height="240" fill="#3A251C"/><rect x="310" y="0" width="130" height="240" fill="#3A251C"/>
        {books}
        <rect x="170" y="26" width="100" height="72" rx="3" fill="#C9A227"/><rect x="176" y="32" width="88" height="60" fill="#F6F2EA"/>
        <rect x="190" y="44" width="60" height="5" rx="2" fill="#3A251C" opacity="0.7"/><rect x="198" y="56" width="44" height="4" rx="2" fill="#3A251C" opacity="0.45"/><rect x="194" y="66" width="52" height="4" rx="2" fill="#3A251C" opacity="0.45"/>
        <circle cx="244" cy="82" r="6" fill="#B23A3A"/>
        <rect x="0" y="300" width="{PW}" height="340" fill="#4A2E20"/><rect x="0" y="300" width="{PW}" height="10" fill="#2A1A12"/>
        <ellipse cx="56" cy="262" rx="64" ry="46" fill="url(#lampglow)"/>
        <rect x="46" y="262" width="8" height="38" fill="#C9A227"/><rect x="26" y="294" width="48" height="8" rx="3" fill="#C9A227"/>
        <path d="M14 262 Q50 228 88 262 Z" fill="#2F6B4F"/><rect x="14" y="260" width="74" height="5" rx="2" fill="#C9A227"/>
        <rect x="378" y="232" width="6" height="66" fill="#C9A227"/><rect x="362" y="294" width="38" height="7" rx="3" fill="#C9A227"/>
        <path d="M344 240 L418 240" stroke="#C9A227" stroke-width="4" stroke-linecap="round"/><circle cx="381" cy="230" r="5" fill="#C9A227"/>
        <path d="M350 240 L340 266 M350 240 L360 266 M412 240 L402 266 M412 240 L422 266" stroke="#C9A227" stroke-width="1.6"/>
        <path d="M336 266 Q350 278 364 266 Z" fill="#C9A227"/><path d="M398 266 Q412 278 426 266 Z" fill="#C9A227"/>
        '''
    if c["room"] == "dental":
        brushes = ''.join(f'<rect x="{x}" y="{y}" width="5" height="34" rx="2" fill="{col}" transform="rotate({r} {x+2} {y+34})"/><rect x="{x-1}" y="{y-2}" width="7" height="10" rx="2" fill="#FFFFFF" transform="rotate({r} {x+2} {y+34})"/>'
                          for x, y, col, r in [(362, 196, "#E76F51", -12), (370, 192, "#5B8DC9", 0), (378, 196, "#F2B63D", 12)])
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="lamp" cx="0.5" cy="0.2" r="0.6"><stop offset="0" stop-color="#FFF7D6" stop-opacity="0.9"/><stop offset="1" stop-color="#FFF7D6" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="0" y="240" width="{PW}" height="6" fill="#FFFFFF" opacity="0.7"/>
        <path d="M0 26 L64 26 L84 50" stroke="#9AA6B2" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <ellipse cx="70" cy="120" rx="70" ry="44" fill="url(#lamp)"/>
        <rect x="40" y="48" width="84" height="40" rx="20" fill="#E6ECF1" stroke="#9AA6B2" stroke-width="3"/>
        <rect x="52" y="78" width="60" height="12" rx="6" fill="#FFF3B0"/>
        <rect x="18" y="140" width="96" height="84" rx="6" fill="#DDE4EA"/><rect x="24" y="146" width="84" height="72" rx="3" fill="#1C2D44"/>
        {_tooth(48, 182, 0.75, "none", "#E9F1F7", 3)}{_tooth(84, 182, 0.75, "none", "#E9F1F7", 3)}
        <rect x="318" y="44" width="104" height="132" rx="8" fill="{c["accent"]}"/><rect x="326" y="52" width="88" height="116" rx="5" fill="#FFFFFF" opacity="0.35"/>
        {_tooth(370, 98, 1.3, "#FFFFFF", "#2E5E66", 3)}
        <path d="M352 92 Q356 86 362 88" stroke="#2E5E66" stroke-width="2.5" fill="none" stroke-linecap="round"/>
        <text x="370" y="158" font-family="Inter" font-weight="800" font-size="16" fill="#2E5E66" text-anchor="middle">SMILE</text>
        <rect x="330" y="230" width="98" height="8" rx="3" fill="#B98B6A"/>
        <path d="M358 230 L356 206 L388 206 L386 230 Z" fill="#7FD1C1"/>{brushes}
        <rect x="398" y="210" width="22" height="20" rx="3" fill="#FFFFFF"/><rect x="401" y="204" width="16" height="7" rx="2" fill="#5B8DC9"/>
        <rect x="0" y="330" width="96" height="310" fill="#FFFFFF"/><rect x="0" y="322" width="102" height="12" rx="3" fill="#D9E2E8"/>
        <rect x="10" y="350" width="76" height="40" rx="4" fill="#EEF2F5"/><rect x="36" y="366" width="24" height="5" rx="2.5" fill="#9AA6B2"/>
        <rect x="10" y="400" width="76" height="40" rx="4" fill="#EEF2F5"/><rect x="36" y="416" width="24" height="5" rx="2.5" fill="#9AA6B2"/>
        <path d="M30 322 Q26 290 40 272 Q46 300 40 322 Z" fill="#4E9F6A"/><path d="M40 322 Q48 286 70 276 Q62 304 52 322 Z" fill="#5FAF5A"/>
        <rect x="24" y="300" width="40" height="22" rx="4" fill="#F2B63D"/>'''
    if c["room"] == "shop":
        awn = ''.join(f'<path d="M{x} 0 L{x+44} 0 L{x+44} 30 Q{x+22} 44 {x} 30 Z" fill="{col}"/>' for x, col in zip(range(0, 440, 44), ["#E07A3F", "#FFF6E8"] * 5))
        jars = ''
        for i, (x, col) in enumerate([(22, "#E9B44C"), (52, "#B5523B"), (82, "#7FA36B"), (112, "#E9B44C")]):
            jars += f'<rect x="{x}" y="96" width="24" height="34" rx="5" fill="{col}" opacity="0.9"/><rect x="{x+2}" y="90" width="20" height="8" rx="2" fill="#6E4B32"/><rect x="{x+4}" y="108" width="16" height="10" rx="2" fill="#FFF6E8"/>'
        for i, (x, w, col) in enumerate([(22, 30, "#2F6F68"), (56, 22, "#E07A3F"), (82, 34, "#F3E3C8"), (120, 24, "#B5523B")]):
            jars += f'<rect x="{x}" y="{176-28-(i%2)*8}" width="{w}" height="{28+(i%2)*8}" rx="4" fill="{col}"/>'
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
                {awn}
        <rect x="10" y="130" width="140" height="8" rx="3" fill="#6E4B32"/><rect x="10" y="176" width="140" height="8" rx="3" fill="#6E4B32"/>
        {jars}
        <path d="M352 52 L330 84 M352 52 L404 84" stroke="#6E4B32" stroke-width="2.5"/><circle cx="352" cy="52" r="4" fill="#6E4B32"/>
        <rect x="318" y="84" width="100" height="44" rx="8" fill="#2F6F68"/><text x="368" y="115" font-family="Inter" font-weight="800" font-size="22" fill="#FFF6E8" text-anchor="middle">OPEN</text>
        <rect x="326" y="142" width="96" height="80" rx="6" fill="#6E4B32"/><rect x="332" y="148" width="84" height="68" rx="3" fill="#2B2B2B"/>
        <rect x="342" y="160" width="44" height="5" rx="2" fill="#FFF6E8" opacity="0.85"/><rect x="342" y="174" width="60" height="5" rx="2" fill="#FFF6E8" opacity="0.7"/><rect x="342" y="188" width="36" height="5" rx="2" fill="#E9B44C" opacity="0.9"/><rect x="342" y="202" width="52" height="5" rx="2" fill="#FFF6E8" opacity="0.7"/>
        <rect x="0" y="300" width="{PW}" height="340" fill="#8A5E3C"/><rect x="0" y="300" width="{PW}" height="12" fill="#6E4B32"/>
        <rect x="16" y="252" width="64" height="48" rx="6" fill="#3A3F47"/><rect x="24" y="258" width="48" height="18" rx="3" fill="#9FD8CB"/><rect x="24" y="282" width="10" height="8" rx="2" fill="#C9CED6"/><rect x="38" y="282" width="10" height="8" rx="2" fill="#C9CED6"/><rect x="52" y="282" width="10" height="8" rx="2" fill="#E07A3F"/>
        <path d="M376 300 L372 270 L412 270 L408 300 Z" fill="#E07A3F"/><path d="M392 270 Q378 240 386 226 Q396 244 394 270 Z" fill="#4E9F6A"/><path d="M394 270 Q404 238 420 232 Q414 254 398 270 Z" fill="#5FAF5A"/><path d="M388 270 Q370 252 368 240 Q384 248 392 270 Z" fill="#5FAF5A"/>
        <rect x="104" y="276" width="38" height="24" rx="4" fill="#FFF6E8"/><path d="M142 282 Q152 282 152 290 Q152 296 142 296" stroke="#FFF6E8" stroke-width="4" fill="none"/>'''
    if c["room"] == "devroom":
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <radialGradient id="neon" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c["accent"]}" stop-opacity="0.35"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity="0"/></radialGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <ellipse cx="74" cy="72" rx="80" ry="54" fill="url(#neon)"/>
        <text x="74" y="90" font-family="Inter" font-weight="700" font-size="46" fill="none" stroke="{c["accent"]}" stroke-width="3" text-anchor="middle">&lt;/&gt;</text>
        <rect x="300" y="104" width="128" height="8" rx="3" fill="#0B0D14"/>
        <rect x="312" y="62" width="12" height="42" rx="2" fill="#82AAFF"/><rect x="326" y="70" width="10" height="34" rx="2" fill="#F78C6C"/><rect x="338" y="58" width="14" height="46" rx="2" fill="#FFCB6B"/>
        <path d="M376 104 Q368 104 368 94 Q368 84 380 84 Q378 74 388 72 Q398 72 398 82 L408 82 Q404 88 397 88 Q408 92 406 100 Q404 104 396 104 Z" fill="#FFD43B"/>
        <circle cx="391" cy="79" r="1.8" fill="#1B2A4A"/><path d="M398 82 L408 82 Q404 88 397 88 Z" fill="#F78C6C"/>
        <rect x="0" y="252" width="{PW}" height="12" fill="#5B4636"/><rect x="0" y="264" width="{PW}" height="6" fill="#3E2F24"/>
        {_monitor(14, 150, 104, 72, 0)}
        {_monitor(334, 150, 94, 72, 3)}
        <rect x="18" y="232" width="20" height="20" rx="4" fill="#E76F51"/><path d="M38 237 Q47 237 47 243 Q47 249 38 248" stroke="#E76F51" stroke-width="3.5" fill="none"/>
        <path d="M23 228 Q20 222 24 216 M31 228 Q28 222 32 216" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.5" stroke-linecap="round"/>
        <path d="M410 234 Q404 216 414 206 Q418 222 414 234 Z" fill="#4E9F6A"/><path d="M414 234 Q420 214 432 210 Q428 226 418 236 Z" fill="#5FAF5A"/><path d="M406 236 Q394 224 396 214 Q408 222 410 236 Z" fill="#5FAF5A"/>
        <path d="M404 236 L426 236 L423 252 L407 252 Z" fill="#C97B5A"/>
        <rect x="18" y="300" width="70" height="44" rx="5" fill="{c["accent"]}" opacity="0.85" transform="rotate(-5 53 322)"/><rect x="28" y="314" width="40" height="5" rx="2" fill="#14121F" opacity="0.6" transform="rotate(-5 53 322)"/><rect x="28" y="326" width="28" height="5" rx="2" fill="#14121F" opacity="0.6" transform="rotate(-5 53 322)"/>'''
    if c["room"] == "clinic":
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="0" y="236" width="{PW}" height="8" fill="#FFFFFF" opacity="0.6"/>
        <rect x="24" y="52" width="132" height="94" rx="8" fill="#1B2A4A"/><rect x="31" y="59" width="118" height="80" rx="4" fill="#0F2233"/>
        <path d="M38 104 L64 104 L72 88 L80 122 L90 76 L98 112 L104 104 L142 104" stroke="#5FE0B7" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
        <rect x="80" y="146" width="20" height="18" fill="#1B2A4A"/><rect x="62" y="162" width="56" height="7" rx="3" fill="#1B2A4A"/>
        <rect x="34" y="186" width="96" height="44" rx="6" fill="#FFFFFF" opacity="0.85"/><rect x="44" y="198" width="54" height="6" rx="3" fill="#9FC3C4"/><rect x="44" y="212" width="72" height="6" rx="3" fill="#9FC3C4"/>
        <rect x="318" y="48" width="98" height="132" rx="6" fill="#FFFFFF"/>
        <text x="367" y="86" font-family="Inter" font-weight="700" font-size="30" fill="#1B2A4A" text-anchor="middle">E</text>
        <text x="367" y="114" font-family="Inter" font-weight="700" font-size="20" fill="#1B2A4A" text-anchor="middle">F P</text>
        <text x="367" y="136" font-family="Inter" font-weight="700" font-size="14" fill="#1B2A4A" text-anchor="middle">T O Z</text>
        <text x="367" y="154" font-family="Inter" font-weight="700" font-size="10" fill="#1B2A4A" text-anchor="middle">L P E D</text>
        <rect x="350" y="200" width="40" height="40" rx="6" fill="#2A9D8F"/><path d="M370 208 L370 232 M358 220 L382 220" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>
        <path d="M26 330 Q22 286 44 262 Q48 300 40 330 Z" fill="#4E9F6A"/><path d="M40 330 Q46 280 78 266 Q66 304 54 330 Z" fill="#5FAF5A"/>
        <rect x="24" y="326" width="42" height="40" rx="6" fill="#F4F1DE"/>
        <rect x="380" y="296" width="30" height="62" rx="6" fill="#FFFFFF"/><rect x="386" y="282" width="18" height="16" rx="3" fill="#56CCF2"/><rect x="384" y="316" width="22" height="18" rx="2" fill="#56CCF2" opacity="0.6"/>'''
    if c["room"] == "classroom":
        chalk = 'stroke="#EEF3E8" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.85"'
        return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="10" y="34" width="420" height="200" rx="8" fill="#B07A45"/><rect x="20" y="44" width="400" height="180" rx="4" fill="#2F5D4A"/>
        <rect x="14" y="226" width="412" height="10" rx="3" fill="#8A5A30"/><rect x="60" y="220" width="20" height="6" rx="2" fill="#F4F1DE"/><rect x="350" y="220" width="26" height="6" rx="2" fill="#F2B63D"/>
        <text x="34" y="96" font-family="Inter" font-weight="600" font-size="30" fill="#EEF3E8" opacity="0.85">a+b</text>
        <path d="M36 120 L104 120" {chalk}/>
        <text x="34" y="160" font-family="Inter" font-weight="600" font-size="26" fill="#EEF3E8" opacity="0.85">2×3=6</text>
        <path d="M44 188 L60 204 L92 176" {chalk}/>
        <text x="334" y="96" font-family="Inter" font-weight="700" font-size="32" fill="#EEF3E8" opacity="0.85">ABC</text>
        <circle cx="378" cy="150" r="26" {chalk}/><path d="M352 150 L404 150 M378 124 C364 138 364 162 378 176 C392 162 392 138 378 124" {chalk}/>
        <rect x="24" y="304" width="88" height="16" rx="3" fill="#56CCF2"/><rect x="30" y="288" width="78" height="16" rx="3" fill="#F2B63D"/><rect x="22" y="320" width="94" height="16" rx="3" fill="#E76F51"/>
        <circle cx="70" cy="270" r="17" fill="#D64545"/><path d="M70 254 Q72 246 78 242" stroke="#5B3A1E" stroke-width="3" fill="none"/><ellipse cx="80" cy="248" rx="8" ry="4" fill="#5FAF5A" transform="rotate(-25 80 248)"/>
        <circle cx="378" cy="292" r="30" fill="#F4F1DE"/><circle cx="378" cy="292" r="25" fill="#FFFFFF" stroke="#1B2A4A" stroke-width="3"/>
        <path d="M378 292 L378 274 M378 292 L390 298" stroke="#1B2A4A" stroke-width="3.5" stroke-linecap="round"/>'''
    if c["room"] == "office":
        b = f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3F4"/><stop offset="1" stop-color="#FCE8B8"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>
        <rect x="22" y="56" width="150" height="170" rx="8" fill="#0E1426"/><rect x="30" y="64" width="134" height="154" rx="4" fill="url(#sky)"/>
        <rect x="42" y="150" width="24" height="68" fill="#5B7BB0"/><rect x="70" y="120" width="30" height="98" fill="#40598A"/><rect x="104" y="140" width="22" height="78" fill="#6C8CC0"/><rect x="130" y="166" width="28" height="52" fill="#40598A"/>
        <rect x="95" y="64" width="5" height="154" fill="#0E1426"/><rect x="30" y="136" width="134" height="5" fill="#0E1426"/>
        <rect x="290" y="66" width="130" height="120" rx="8" fill="#F4F1DE"/>
        <rect x="308" y="130" width="18" height="40" rx="3" fill="#56CCF2"/><rect x="334" y="108" width="18" height="62" rx="3" fill="#F2B63D"/><rect x="360" y="120" width="18" height="50" rx="3" fill="#E76F51"/><rect x="386" y="90" width="18" height="80" rx="3" fill="#2A9D8F"/>
        <path d="M306 100 L338 88 L366 96 L402 76" stroke="#1B2A4A" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <rect x="352" y="232" width="62" height="54" rx="5" fill="#F2B63D" opacity="0.9" transform="rotate(5 383 259)"/>'''
        return b
    books_l = [(24, 22, "#E76F51"), (48, 16, "#56CCF2"), (66, 24, "#F2B63D"), (92, 14, "#8E7CC3"), (108, 20, "#2A9D8F")]
    books_r = [(312, 18, "#8E7CC3"), (332, 24, "#E76F51"), (358, 14, "#F4F1DE"), (374, 22, "#2A9D8F"), (398, 18, "#56CCF2")]
    b = f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient>
    <radialGradient id="g" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FFE9A8" stop-opacity="0.55"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></radialGradient></defs>
    <rect width="{PW}" height="{PH}" fill="url(#w)"/>
    <circle cx="372" cy="70" r="150" fill="url(#g)"/>'''
    for x, w, col in books_l + books_r:
        h = 70 + (x * 7) % 34
        b += f'<rect x="{x}" y="{196-h}" width="{w}" height="{h}" rx="3" fill="{col}"/>'
    b += '<rect x="10" y="196" width="130" height="9" rx="3" fill="#0E1630"/><rect x="300" y="196" width="130" height="9" rx="3" fill="#0E1630"/>'
    # pinned notes
    b += '<rect x="34" y="250" width="54" height="54" rx="4" fill="#F2B63D" opacity="0.9" transform="rotate(-6 61 277)"/><rect x="356" y="262" width="50" height="50" rx="4" fill="#56CCF2" opacity="0.85" transform="rotate(7 381 287)"/>'
    return b

def body(c):
    if c["outfit_style"] == "quarter_zip_oxford":
        return _quarter_zip_oxford(c)
    if c["outfit_style"] == "camp_collar_wave_shirt":
        return _camp_collar_wave_shirt(c)
    if c["outfit_style"] == "fr_shirt_leather_apron":
        return _fr_shirt_leather_apron(c)
    if c["outfit_style"] == "tweed_jacket_knit_tie":
        return _tweed_jacket_knit_tie(c)
    if c["outfit_style"] == "plum_collarless_blazer":
        return _plum_collarless_blazer(c)
    if c["outfit_style"] == "striped_shirt_waistcoat":
        return _striped_shirt_waistcoat(c)
    if c["outfit_style"] == "shawl_cardigan_headphones":
        return _shawl_cardigan_headphones(c)
    if c["outfit_style"] == "suit_knit_tie":
        return _suit_knit_tie(c)
    if c["outfit_style"] == "guide_raincoat":
        return _guide_raincoat(c)
    if c["outfit_style"] == "physio_polo":
        return _physio_polo(c)
    if c["outfit_style"] == "cardigan_blouse_lanyard":
        return _cardigan_blouse_lanyard(c)
    if c["outfit_style"] == "knit_polo":
        return _knit_polo(c)
    if c["outfit_style"] == "indigo_smock":
        return _indigo_smock(c)
    if c["outfit_style"] == "quilted_jacket_keys":
        return _quilted_jacket_keys(c)
    if c["outfit_style"] == "station_fleece":
        return _station_fleece(c)
    if c["outfit_style"] == "care_tunic_gilet":
        return _care_tunic_gilet(c)
    if c["outfit_style"] == "crew_jacket_scarf":
        return _crew_jacket_scarf(c)
    if c["outfit_style"] == "utility_overshirt":
        return _utility_overshirt(c)
    if c["outfit_style"] == "vneck_lanyard_cards":
        return _vneck_lanyard_cards(c)
    if c["outfit_style"] == "baker_apron":
        return _baker_apron(c)
    if c["outfit_style"] == "track_jacket":
        return _track_jacket(c)
    if c["outfit_style"] == "linen_jacket":
        return _linen_jacket(c)
    if c["outfit_style"] == "agency_cardigan":
        return _agency_cardigan(c)
    if c["outfit_style"] == "joiner_apron":
        return _joiner_apron(c)
    if c["outfit_style"] == "rust_blazer":
        return _rust_blazer(c)
    if c["outfit_style"] == "sweater_headset":
        return _sweater_headset(c)
    if c["outfit_style"] == "cleaning_tabard":
        return _cleaning_tabard(c)
    if c["outfit_style"] == "cable_jumper":
        return _cable_jumper(c)
    if c["outfit_style"] == "paramedic_uniform":
        return _paramedic_uniform(c)
    if c["outfit_style"] == "canvas_gilet":
        return _canvas_gilet(c)
    if c["outfit_style"] == "overshirt_tee":
        o = c["outfit"]; sh = c["outfit_shade"]; t = c["tee"]; ts = c["tee_shade"]; a = c["accent"]
        torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
        L = "M34 640 C34 522 88 464 168 444 L184 470 L192 640 Z"
        R = "M406 640 C406 522 352 464 272 444 L256 470 L248 640 Z"
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{t}"/>
    <path d="M182 450 Q220 492 258 450" stroke="{ts}" stroke-width="9" fill="none" stroke-linecap="round"/>
    <path d="M186 446 Q220 484 254 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M196 540 C206 552 234 552 244 540" stroke="{ts}" stroke-width="2" fill="none" opacity="0.7"/>
    <path d="{L}" fill="{o}"/><path d="{R}" fill="{o}"/>
    <path d="M34 640 L34 566 C38 522 68 494 102 480 L116 640 Z M406 640 L406 566 C402 522 372 494 338 480 L324 640 Z" fill="{sh}" opacity="0.6"/>
    <path d="M168 444 L150 476 L178 482 L186 470 Z M272 444 L290 476 L262 482 L254 470 Z" fill="{sh}" stroke="#16223A" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M192 480 L192 640 M248 480 L248 640" stroke="#16223A" stroke-width="2" opacity="0.6"/>
    {''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#C9CED6"/><circle cx="{x}" cy="{y}" r="1.2" fill="#6A7280"/>' for y in (520, 566, 612) for x in (186,))}
    <rect x="112" y="512" width="46" height="44" rx="3" fill="{o}" stroke="{sh}" stroke-width="2.5"/>
    <path d="M110 512 L160 512 L156 528 L114 528 Z" fill="{sh}"/><circle cx="135" cy="522" r="2.4" fill="#C9CED6"/>
    <rect x="282" y="512" width="46" height="44" rx="3" fill="{o}" stroke="{sh}" stroke-width="2.5"/>
    <path d="M280 512 L330 512 L326 528 L284 528 Z" fill="{sh}"/><circle cx="305" cy="522" r="2.4" fill="#C9CED6"/>
    <rect x="296" y="500" width="5" height="20" rx="2" fill="{a}"/>
    <path d="M80 640 C84 592 94 562 110 536 M360 640 C356 592 346 562 330 536" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M190 456 C188 500 196 540 206 566 M250 456 C252 500 244 540 234 566" stroke="{a}" stroke-width="5" fill="none"/>
    <rect x="186" y="562" width="68" height="46" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="186" y="562" width="68" height="10" rx="5" fill="{o}"/><rect x="186" y="567" width="68" height="5" fill="{o}"/>
    <text x="220" y="570.5" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">KESTREL CYCLES</text>
    <g transform="translate(200 586)"><path d="M-8 -1 Q-3 -6 0 -2 Q4 -7 9 -5 Q4 -2 2 1 L5 5 L0 3 L-3 5 L-2 1 Q-5 1 -8 -1 Z" fill="{a}"/></g>
    <text x="212" y="590" font-family="Inter" font-weight="800" font-size="7.4" fill="#1F2E4F">KARIM</text>
    <text x="220" y="602" font-family="Inter" font-weight="600" font-size="4.6" fill="#5A6470" text-anchor="middle">PROJECT LEAD</text>"""
    if c["outfit_style"] == "velvet_blazer":
        o = c["outfit"]; sh = c["outfit_shade"]; t = c["tee"]; ts = c["tee_shade"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        L = "M36 640 C36 524 88 464 166 444 L196 560 L190 640 Z"
        R = "M404 640 C404 524 352 464 274 444 L244 560 L250 640 Z"
        stripes = ''.join(f'<rect x="150" y="{y}" width="140" height="5" fill="#2B2E3A" opacity="0.85"/>' for y in range(486, 640, 16))
        return f"""
    <defs><clipPath id="vbT"><path d="{torso}"/></clipPath>
    <radialGradient id="vbL" cx="0.45" cy="0.35" r="0.6"><stop offset="0" stop-color="#7A3E73"/><stop offset="1" stop-color="{o}"/></radialGradient>
    <radialGradient id="vbR" cx="0.55" cy="0.35" r="0.6"><stop offset="0" stop-color="#7A3E73"/><stop offset="1" stop-color="{o}"/></radialGradient></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{t}"/>
    <g clip-path="url(#vbT)">{stripes}</g>
    <path d="M190 448 Q220 486 250 448 Z" fill="{c["skin_shade"]}"/>
    <path d="M188 448 Q220 490 252 448" stroke="{ts}" stroke-width="5" fill="none"/>
    <path d="M200 462 Q220 486 240 462" stroke="{a}" stroke-width="1.6" fill="none"/><circle cx="220" cy="477" r="3" fill="{a}"/>
    <path d="{L}" fill="url(#vbL)"/><path d="{R}" fill="url(#vbR)"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.55"/>
    <path d="M166 444 L144 486 L170 494 L158 508 L196 560 Z" fill="{sh}"/>
    <path d="M274 444 L296 486 L270 494 L282 508 L244 560 Z" fill="{sh}"/>
    <path d="M160 462 L150 484 M280 462 L290 484" stroke="#8A4A82" stroke-width="3" opacity="0.6" stroke-linecap="round"/>
    <path d="M166 444 L196 560 M274 444 L244 560" stroke="#2E1229" stroke-width="2" opacity="0.5"/>
    <g transform="translate(284 500) rotate(-8)">
      <ellipse cx="-4" cy="10" rx="5" ry="3.8" fill="{a}" transform="rotate(-20 -4 10)"/><ellipse cx="10" cy="7" rx="5" ry="3.8" fill="{a}" transform="rotate(-20 10 7)"/>
      <path d="M0.5 9 L0.5 -8 L14.5 -11 L14.5 6" stroke="{a}" stroke-width="2.4" fill="none" stroke-linejoin="round"/>
      <path d="M0.5 -8 L14.5 -11 L14.5 -6 L0.5 -3 Z" fill="{a}"/>
      <circle cx="-5" cy="9" r="1.2" fill="#FFF3C8"/>
    </g>
    <path d="M100 590 L150 584 M290 584 L340 590" stroke="{sh}" stroke-width="4" stroke-linecap="round"/>
    <circle cx="192" cy="604" r="5.5" fill="#2E1229"/><circle cx="192" cy="604" r="2" fill="{a}"/>
    <path d="M70 640 C74 590 86 560 104 534 M370 640 C366 590 354 560 336 534" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M60 600 C70 560 96 520 130 500 M380 600 C370 560 344 520 310 500" stroke="#9A5A92" stroke-width="6" fill="none" opacity="0.25" stroke-linecap="round"/>"""
    if c["outfit_style"] == "polo_cardigan":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; cg = c["cardigan"]; cs = c["cardigan_shade"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        knit = ''.join(f'<path d="M{x} 500 L{x} 640" stroke="{cs}" stroke-width="1.2" opacity="0.5"/>' for x in list(range(60, 150, 10)) + list(range(300, 392, 10)))
        return f"""
    <defs><clipPath id="ctorso"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M196 450 L220 470 L244 450 L238 520 L202 520 Z" fill="{c["skin_shade"]}"/>
    <path d="M220 470 L220 520" stroke="{sh}" stroke-width="2"/><path d="M204 520 L236 520" stroke="{sh}" stroke-width="3"/>
    {''.join(f'<circle cx="226" cy="{y}" r="2.8" fill="#EDEFF2"/>' for y in (484, 502))}
    <path d="M176 440 L152 480 L196 476 L220 470 L192 448 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M264 440 L288 480 L244 476 L220 470 L248 448 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <g clip-path="url(#ctorso)">
    <path d="M20 640 L20 520 C40 480 100 458 160 448 C150 500 152 560 160 640 Z" fill="{cg}"/>
    <path d="M420 640 L420 520 C400 480 340 458 280 448 C290 500 288 560 280 640 Z" fill="{cg}"/>
    {knit}
    <path d="M160 448 C150 500 152 560 160 640 M280 448 C290 500 288 560 280 640" stroke="{cs}" stroke-width="7" fill="none"/>
    {''.join(f'<circle cx="{150 if i % 2 == 0 else 151}" cy="{y}" r="3.4" fill="#EDEAE3"/>' for i, y in enumerate((530, 572, 614)))}
    <path d="M36 640 L36 570 C40 530 66 500 100 486 L112 640 Z M404 640 L404 570 C400 530 374 500 340 486 L328 640 Z" fill="#000000" opacity="0.1"/>
    </g>
    <g transform="translate(178 506)">
      <path d="M0 10 C-6 4 -6 -2 0 -6 C4 -2 6 2 4 8 Z" fill="#A6D66F"/><path d="M2 10 C10 6 14 0 12 -6 C6 -4 2 2 2 10 Z" fill="#8CC56B"/>
    </g>
    <path d="M200 452 C194 500 198 540 208 570 M240 452 C246 500 242 540 232 570" stroke="{a}" stroke-width="5" fill="none"/>
    <rect x="186" y="566" width="68" height="44" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="186" y="566" width="68" height="10" rx="5" fill="{o}"/><rect x="186" y="571" width="68" height="5" fill="{o}"/><text x="220" y="574" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">WILLOWBROOK</text>
    {''.join(f'<circle cx="{194 + j*5}" cy="{586 + (1 if j % 2 else -1)}" r="3" fill="#8CC56B"/>' for j in range(3))}<circle cx="210" cy="585" r="3.6" fill="#A6D66F"/>
    <text x="218" y="590" font-family="Inter" font-weight="800" font-size="7.4" fill="#2F5E3A">MAYA</text>
    <text x="220" y="603" font-family="Inter" font-weight="600" font-size="4.6" fill="#5A6470" text-anchor="middle">ROOM LEADER</text>"""
    if c["outfit_style"] == "gingham_shirt":
        o = c["outfit"]; sh = c["outfit_shade"]; ck = c["check"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        grid = ''.join(f'<rect x="{x}" y="430" width="9" height="210" fill="{ck}" opacity="0.45"/>' for x in range(30, 412, 18))
        grid += ''.join(f'<rect x="30" y="{y}" width="382" height="9" fill="{ck}" opacity="0.45"/>' for y in range(436, 640, 18))
        return f"""
    <defs><clipPath id="gtorso"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#gtorso)">{grid}
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="#000000" opacity="0.12"/></g>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.8"/>
    <path d="M192 448 Q220 468 248 448 L220 506 Z" fill="{c["skin_shade"]}"/>
    <path d="M172 440 L158 486 L208 470 L196 450 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M268 440 L282 486 L232 470 L244 450 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M220 506 L220 640" stroke="{sh}" stroke-width="2.5"/>
    {''.join(f'<circle cx="226" cy="{y}" r="2.8" fill="#F4F6F8"/>' for y in (524, 562, 600))}
    <rect x="128" y="520" width="48" height="40" rx="3" fill="none" stroke="{sh}" stroke-width="2.5"/>
    <path d="M128 528 L176 528" stroke="{sh}" stroke-width="2"/>
    <rect x="140" y="506" width="5" height="22" rx="2" fill="#2B2F36"/>
    <path d="M182 452 C176 500 186 540 202 566 M258 452 C264 500 254 540 238 566" stroke="#1F3A5C" stroke-width="5" fill="none"/>
    <rect x="188" y="562" width="64" height="46" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="188" y="562" width="64" height="10" rx="5" fill="{o}"/><rect x="188" y="567" width="64" height="5" fill="{o}"/>
    <rect x="194" y="578" width="16" height="10" rx="2.5" fill="{o}"/><circle cx="198" cy="589" r="2" fill="#2B2F36"/><circle cx="206" cy="589" r="2" fill="#2B2F36"/>
    <text x="214" y="586" font-family="Inter" font-weight="800" font-size="7" fill="#1F3A5C">RAVI</text>
    <text x="194" y="600" font-family="Inter" font-weight="600" font-size="4.6" fill="#5A6470">TALENT PARTNER</text>"""
    if c["outfit_style"] == "creator_sweatshirt":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; cr = c["cream"]
        torso = "M30 640 C30 520 86 462 172 446 Q220 466 268 446 C354 462 410 520 410 640 Z"
        ribs = ''.join(f'<path d="M{220 + 44*math.cos(math.radians(t)):.1f} {446 + 30*math.sin(math.radians(t)):.1f} L{220 + 52*math.cos(math.radians(t)):.1f} {448 + 36*math.sin(math.radians(t)):.1f}" stroke="{sh}" stroke-width="1.4" opacity="0.7"/>' for t in range(14, 170, 9))
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M30 640 L30 560 C34 516 66 488 100 476 L116 640 Z M410 640 L410 560 C406 516 374 488 340 476 L324 640 Z" fill="{sh}" opacity="0.55"/>
    <path d="M100 476 C112 520 116 580 112 640 M340 476 C328 520 324 580 328 640" stroke="{sh}" stroke-width="3" fill="none" stroke-dasharray="1 0"/>
    <path d="M178 447 Q220 486 262 447" stroke="{sh}" stroke-width="13" fill="none" stroke-linecap="round"/>
    {ribs}
    <path d="M170 570 C190 586 250 586 270 570" stroke="{sh}" stroke-width="2.5" fill="none" opacity="0.6"/>
    <g transform="translate(112 546)">
      <path d="M0 22 C0 12 0 6 0 0" stroke="{cr}" stroke-width="2.6" fill="none" stroke-linecap="round"/>
      <path d="M0 8 C-4 -2 -14 -4 -20 -2 C-16 6 -8 10 0 8 Z" fill="{cr}"/><path d="M0 2 C4 -8 14 -10 20 -8 C16 0 8 4 0 2 Z" fill="{a}"/>
      <text x="28" y="4" font-family="Inter" font-weight="800" font-size="8" fill="{cr}" letter-spacing="0.5">TINY</text>
      <text x="28" y="14" font-family="Inter" font-weight="800" font-size="8" fill="{cr}" letter-spacing="0.5">BALCONY</text>
      <text x="28" y="22" font-family="Inter" font-weight="700" font-size="4.6" fill="{a}" letter-spacing="1.6">GARDEN</text>
    </g>
    <path d="M262 480 C268 520 266 560 272 640" stroke="#1E2026" stroke-width="1.6" fill="none" opacity="0.8"/>
    <rect x="254" y="462" width="16" height="7" rx="1.5" fill="#B8BEC6" transform="rotate(-20 262 466)"/>
    <rect x="256" y="466" width="11" height="17" rx="5" fill="#1E2026" transform="rotate(-20 262 474)"/>
    <circle cx="263" cy="471" r="2" fill="#4A5060"/>
    <path d="M70 640 C74 590 86 556 100 528 M370 640 C366 590 354 556 340 528" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "trade_polo":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.55"/>
    <path d="M104 480 C112 520 116 560 116 640 M336 480 C328 520 324 560 324 640" stroke="{sh}" stroke-width="3" fill="none"/>
    <path d="M196 450 L220 470 L244 450 L238 530 L202 530 Z" fill="{c["skin_shade"]}"/>
    <path d="M200 452 L220 470 L240 452" stroke="{sh}" stroke-width="2" fill="none"/>
    <path d="M220 470 L220 530" stroke="{sh}" stroke-width="2"/><path d="M204 530 L236 530" stroke="{sh}" stroke-width="3"/>
    {''.join(f'<circle cx="227" cy="{y}" r="3" fill="#EDEFF2"/>' for y in (484, 502, 520))}
    <path d="M176 440 L150 482 L196 476 L220 470 L192 448 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M264 440 L290 482 L244 476 L220 470 L248 448 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M156 476 L194 471 M284 476 L246 471" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
    <path d="M124 506 C118 500 118 494 122 488 C126 494 130 498 130 502 C130 506 127 508 124 506 Z" transform="translate(0 0)" fill="#7FD3EC"/>
    <text x="134" y="503" font-family="Inter" font-weight="800" font-size="7.6" fill="#FFFFFF" letter-spacing="0.3">BRIGHTWATER</text>
    <text x="134" y="512" font-family="Inter" font-weight="600" font-size="4.4" fill="{a}" letter-spacing="0.6">PLUMBING &amp; HEATING</text>
    <rect x="262" y="540" width="70" height="66" rx="5" fill="{o}" stroke="{sh}" stroke-width="3"/><path d="M260 540 L334 540 L332 558 L262 558 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <rect x="276" y="510" width="6" height="38" rx="2" fill="#F2C230"/><path d="M276 510 L279 502 L282 510 Z" fill="#E7C9A0"/>
    <rect x="290" y="514" width="12" height="34" rx="4" fill="#2B2F36"/><rect x="290" y="512" width="12" height="7" rx="2" fill="{a}"/>
    <rect x="310" y="522" width="5" height="26" rx="2" fill="#2F7BC0"/>
    <rect x="150" y="560" width="72" height="34" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5" transform="rotate(-3 186 577)"/>
    <g transform="rotate(-3 186 577)"><rect x="150" y="560" width="72" height="9" rx="4" fill="{a}"/><rect x="150" y="565" width="72" height="4" fill="{a}"/>
    <text x="186" y="582" font-family="Inter" font-weight="800" font-size="8" fill="{o}" text-anchor="middle">CALLUM</text>
    <text x="186" y="590" font-family="Inter" font-weight="600" font-size="4.6" fill="#5A6470" text-anchor="middle">HEATING ENGINEER</text></g>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "tunic_scarf":
        o = c["outfit"]; sh = c["outfit_shade"]; s = c["scarf"]; ss = c["scarf_shade"]; sd = c["scarf_dot"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        scarf = "M150 452 C176 446 196 452 204 470 C186 520 170 580 160 640 L96 640 C108 580 124 510 150 452 Z"
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{sd}"/>' for x, y in ((160, 478), (176, 470), (150, 510), (168, 504), (142, 544), (158, 538), (136, 578), (152, 572), (128, 612), (146, 606), (188, 480)))
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.6"/>
    <path d="M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M190 448 Q220 470 250 448 L234 500 L220 512 L206 500 Z" fill="{c["skin_shade"]}"/>
    <path d="M186 448 Q220 474 254 448" stroke="{a}" stroke-width="4" fill="none"/>
    <path d="M206 500 L220 512 L234 500" stroke="{a}" stroke-width="4" fill="none" stroke-linejoin="round"/>
    {''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{a}"/>' for x, y in ((200, 468), (240, 468), (210, 486), (230, 486), (220, 524), (220, 538), (220, 552)))}
    <path d="M220 560 L220 640" stroke="{sh}" stroke-width="3" opacity="0.8"/>
    <path d="{scarf}" fill="{s}"/>
    <path d="M150 452 C176 446 196 452 204 470 C190 466 172 464 156 470 Z" fill="{ss}"/>
    {dots}
    <path d="M118 600 C126 560 138 520 152 486" stroke="{ss}" stroke-width="3" fill="none" opacity="0.7"/>
    <path d="M100 640 L160 640" stroke="{sd}" stroke-width="6"/>
    <rect x="250" y="560" width="70" height="26" rx="4" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.2" transform="rotate(-4 281 573)"/>
    <g transform="rotate(-4 281 573)"><path d="M256 572 C257 567 261 565 265 566 L272 564 L267 568 C268 572 265 575 261 575 C258 575 256 574 256 572 Z" fill="#2E9CCB"/>
    <text x="275" y="571" font-family="Inter" font-weight="800" font-size="6.4" fill="#1F3A5C">FARAH</text>
    <text x="275" y="579" font-family="Inter" font-weight="600" font-size="4.4" fill="#5A6470">ACCOUNTS LEAD</text></g>"""
    if c["outfit_style"] == "quarter_zip":
        o = c["outfit"]; sh = c["outfit_shade"]; s = c["shirt"]; ss = c["shirt_shade"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.6"/>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M60 628 L380 628" stroke="{sh}" stroke-width="10" opacity="0.7"/>
    <path d="M190 446 L220 500 L250 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M186 444 L202 472 L176 476 Z M254 444 L238 472 L264 476 Z" fill="{s}" stroke="{ss}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M168 440 C176 462 196 490 214 520 L214 540 L226 540 L226 520 C244 490 264 462 272 440 C262 452 250 456 240 454 L220 500 L200 454 C190 456 178 452 168 440 Z" fill="{sh}"/>
    <path d="M172 442 C180 462 198 488 216 516 M268 442 C260 462 242 488 224 516" stroke="{o}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M220 500 L220 540" stroke="#C9CED6" stroke-width="3"/>
    <rect x="215" y="536" width="10" height="16" rx="3" fill="{a}"/><circle cx="220" cy="548" r="2" fill="#FFFFFF" opacity="0.8"/>
    <path d="M162 470 C170 520 186 556 204 578 M278 470 C270 520 254 556 236 578" stroke="{a}" stroke-width="5" fill="none"/>
    <rect x="186" y="572" width="68" height="46" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="186" y="572" width="68" height="10" rx="5" fill="#24433A"/><rect x="186" y="577" width="68" height="5" fill="#24433A"/>
    <path d="M192 580 C189 575 191 572 196 571 C196 576 195 578 192 580 Z" fill="#8CC56E"/>
    <circle cx="202" cy="597" r="8" fill="{c["skin"]}"/><path d="M194 595 C194 587 210 587 210 595 Z" fill="{c["hair"]}"/>
    <text x="214" y="594" font-family="Inter" font-weight="800" font-size="6.5" fill="{o}">MATEO</text>
    <text x="214" y="603" font-family="Inter" font-weight="600" font-size="4.6" fill="#5A6470">NEW STARTER</text>
    <rect x="194" y="609" width="52" height="5" rx="2" fill="{a}"/>
    <rect x="292" y="488" width="34" height="14" rx="3" fill="#FFFFFF" opacity="0.95" transform="rotate(-6 309 495)"/>
    <text x="309" y="498" font-family="Inter" font-weight="800" font-size="7" fill="{a}" text-anchor="middle" transform="rotate(-6 309 495)">DAY 1</text>"""
    if c["outfit_style"] == "rugby_shirt":
        o = c["outfit"]; sh = c["outfit_shade"]; st = c["stripe"]; cl = c["collar"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        stripes = ''.join(f'<rect x="0" y="{y}" width="{PW}" height="26" fill="{st}"/>' for y in (492, 556, 620))
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <defs><clipPath id="torso"><path d="{torso}"/></clipPath></defs>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#torso)">{stripes}
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="#000000" opacity="0.14"/></g>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.7"/>
    <rect x="204" y="452" width="32" height="70" rx="3" fill="{cl}"/>
    <path d="M220 456 L220 520" stroke="#D8D2C2" stroke-width="2"/>
    <circle cx="220" cy="476" r="3.2" fill="#BDB5A2"/><circle cx="220" cy="496" r="3.2" fill="#BDB5A2"/>
    <path d="M168 444 L150 488 L206 470 L200 452 Z" fill="{cl}" stroke="#D8D2C2" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M272 444 L290 488 L234 470 L240 452 Z" fill="{cl}" stroke="#D8D2C2" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M184 456 Q220 474 256 456" stroke="#000000" stroke-width="3" fill="none" opacity="0.15"/>
    <path d="M158 486 C168 530 180 556 196 572 M282 486 C272 530 260 556 244 572" stroke="#5E9F8A" stroke-width="4" fill="none"/>
    <rect x="186" y="568" width="68" height="44" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <path d="M198 582 C194 576 186 580 190 586 L198 594 L206 586 C210 580 202 576 198 582 Z" fill="{a}"/>
    <text x="214" y="584" font-family="Inter" font-weight="800" font-size="6.5" fill="{o}">OWEN</text>
    <text x="214" y="593" font-family="Inter" font-weight="600" font-size="5" fill="#5A6470">COORDINATOR</text>
    <rect x="194" y="600" width="52" height="6" rx="2" fill="#5E9F8A"/>
    <circle cx="300" cy="474" r="10" fill="{a}" stroke="#FFFFFF" stroke-width="2"/>
    <path d="M300 470 C297 466 292 469 295 473 L300 478 L305 473 C308 469 303 466 300 470 Z" fill="#FFFFFF"/>"""
    if c["outfit_style"] == "cord_blazer":
        o = c["outfit"]; sh = c["outfit_shade"]; s = c["shirt"]; ss = c["shirt_shade"]; a = c["accent"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        L = "M36 640 C36 524 88 464 166 444 L200 562 L192 640 Z"
        R = "M404 640 C404 524 352 464 274 444 L240 562 L248 640 Z"
        cords = lambda x0, x1: "".join(f'<path d="M{x} 430 L{x} 640" stroke="{sh}" stroke-width="1.4" opacity="0.4"/>' for x in range(x0, x1, 7))
        return f"""
    <defs><clipPath id="cbL"><path d="{L}"/></clipPath><clipPath id="cbR"><path d="{R}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{s}"/>
    <path d="M186 448 Q220 470 254 448 L220 510 Z" fill="{c["skin_shade"]}"/>
    <path d="M220 510 L220 640" stroke="{ss}" stroke-width="2"/>
    """ + "".join(f'<circle cx="225" cy="{y}" r="2.6" fill="#E9EEF4"/>' for y in (528, 566, 604)) + f"""
    <path d="{L}" fill="{o}"/><path d="{R}" fill="{o}"/>
    <g clip-path="url(#cbL)">{cords(38, 200)}</g><g clip-path="url(#cbR)">{cords(242, 404)}</g>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.45"/>
    <path d="M166 444 L146 482 L172 492 L160 504 L200 562 Z" fill="{sh}"/>
    <path d="M274 444 L294 482 L268 492 L280 504 L240 562 Z" fill="{sh}"/>
    <path d="M166 444 L200 562 M274 444 L240 562" stroke="#6E4C14" stroke-width="2" opacity="0.5"/>
    <path d="M178 442 L166 490 L208 480 L192 454 Z" fill="{s}" stroke="{ss}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M262 442 L274 490 L232 480 L248 454 Z" fill="{s}" stroke="{ss}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="298" y="496" width="6" height="30" rx="3" fill="#1E2A44"/><rect x="298" y="494" width="6" height="6" rx="3" fill="#2E3D5E"/><path d="M302 498 L302 516" stroke="#D9B45A" stroke-width="1.8" stroke-linecap="round"/>
    <path d="M280 518 L322 514 L323 521 L281 525 Z" fill="{sh}"/>
    <path d="M100 590 L150 584 M290 584 L340 590" stroke="{sh}" stroke-width="4" stroke-linecap="round"/>
    <circle cx="196" cy="600" r="5.5" fill="#5A3E14"/><circle cx="196" cy="600" r="2" fill="#8A6A3A"/>
    <path d="M70 640 C74 590 86 560 104 534 M370 640 C366 590 354 560 336 534" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "site_jacket":
        o = c["outfit"]; sh = c["outfit_shade"]; y = c["yoke"]; ys = c["yoke_shade"]; r = c["reflect"]; a = c["accent"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z" fill="{c["tee"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 C182 474 192 500 200 530 L204 640 Z" fill="{o}"/>
    <path d="M404 640 C404 524 352 464 268 446 C258 474 248 500 240 530 L236 640 Z" fill="{o}"/>
    <path d="M36 600 C38 540 70 488 120 466 L150 456 C160 470 166 480 170 492 C130 500 96 520 70 560 Z" fill="{y}"/>
    <path d="M404 600 C402 540 370 488 320 466 L290 456 C280 470 274 480 270 492 C310 500 344 520 370 560 Z" fill="{y}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.45"/>
    <path d="M60 584 C120 560 170 560 202 566 M380 584 C320 560 270 560 238 566" stroke="{r}" stroke-width="12" fill="none"/>
    <path d="M60 584 C120 560 170 560 202 566 M380 584 C320 560 270 560 238 566" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.6" stroke-dasharray="6 5"/>
    <path d="M44 624 L202 626 M396 624 L238 626" stroke="{r}" stroke-width="10"/>
    <path d="M164 440 L156 474 L196 470 L186 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M276 440 L284 474 L244 470 L254 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M200 520 L204 640 M240 520 L236 640" stroke="{sh}" stroke-width="4"/>
    <path d="M201 530 L204 640" stroke="#8A9096" stroke-width="2.5" stroke-dasharray="3 3"/>
    <path d="M184 456 Q220 482 256 456" stroke="#1E2026" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M188 470 C194 500 204 520 216 532 M252 470 C246 500 236 520 224 532" stroke="{a}" stroke-width="3.5" fill="none"/>
    <rect x="204" y="530" width="32" height="42" rx="4" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="208" y="535" width="12" height="14" rx="2" fill="#B8865E"/><rect x="223" y="536" width="10" height="3" rx="1.5" fill="{y}"/><rect x="223" y="542" width="8" height="3" rx="1.5" fill="#9AA6B2"/>
    <rect x="208" y="554" width="24" height="5" rx="1" fill="{a}"/><text x="220" y="568" font-family="Inter" font-weight="800" font-size="5.5" fill="{y}" text-anchor="middle">SITE MGR</text>
    <rect x="276" y="494" width="58" height="22" rx="3" fill="{y}"/>
    <text x="305" y="509" font-family="Inter" font-weight="800" font-size="9" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">REDBANK</text>
    <rect x="114" y="500" width="44" height="40" rx="4" fill="{sh}"/><path d="M114 510 L158 510" stroke="{o}" stroke-width="2"/>
    <rect x="124" y="484" width="5" height="24" rx="2" fill="#1E2026"/><rect x="132" y="488" width="5" height="20" rx="2" fill="{a}"/>
    <path d="M70 640 C74 590 86 560 104 540 M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "knit_cardigan":
        o = c["outfit"]; sh = c["outfit_shade"]; t = c["top"]; ts = c["top_shade"]; a = c["accent"]; g = c["gold"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z" fill="{t}"/>
    <path d="M180 450 Q220 500 260 450" stroke="{ts}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M36 640 C36 524 88 464 168 446 C186 470 196 500 196 540 C196 580 190 612 186 640 Z" fill="{o}"/>
    <path d="M404 640 C404 524 352 464 272 446 C254 470 244 500 244 540 C244 580 250 612 254 640 Z" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.55"/>
    <path d="M168 446 C186 470 196 500 196 540 C196 580 190 612 186 640" stroke="{sh}" stroke-width="12" fill="none"/>
    <path d="M272 446 C254 470 244 500 244 540 C244 580 250 612 254 640" stroke="{sh}" stroke-width="12" fill="none"/>
    """ + "".join(f'<path d="M{x} {y0} L{x} 640" stroke="{sh}" stroke-width="2" opacity="0.55"/>' for x, y0 in ((70, 540), (90, 510), (110, 496), (130, 486), (150, 478), (290, 478), (310, 486), (330, 496), (350, 510), (370, 540))) + f"""
    <rect x="96" y="580" width="56" height="44" rx="6" fill="{o}" stroke="{sh}" stroke-width="3"/><path d="M98 590 L150 590" stroke="{sh}" stroke-width="3"/>
    <rect x="288" y="580" width="56" height="44" rx="6" fill="{o}" stroke="{sh}" stroke-width="3"/><path d="M290 590 L342 590" stroke="{sh}" stroke-width="3"/>
    <path d="M190 458 Q220 520 250 458" stroke="{g}" stroke-width="2" fill="none"/>
    <path d="M220 500 L212 512 L220 526 L228 512 Z" fill="{a}" stroke="{g}" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M216 508 L220 503" stroke="#FFFFFF" stroke-width="1.5" opacity="0.5" stroke-linecap="round"/>"""
    if c["outfit_style"] == "police_uniform":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; v = c["vest"]; vs = c["vest_shade"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.6"/>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M184 452 Q220 478 256 452" stroke="#0F1114" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M124 640 L122 528 C122 498 136 476 164 462 L186 454 Q220 486 254 454 L276 462 C304 476 318 498 318 528 L316 640 Z" fill="{v}"/>
    <path d="M186 454 Q220 486 254 454" stroke="{vs}" stroke-width="4" fill="none"/>
    <path d="M124 600 L316 600" stroke="{vs}" stroke-width="3"/><path d="M122 528 C122 498 136 476 164 462 M318 528 C318 498 304 476 276 462" stroke="{vs}" stroke-width="3" fill="none"/>
    <rect x="80" y="454" width="68" height="22" rx="5" fill="{o}" stroke="{sh}" stroke-width="2" transform="rotate(-24 114 465)"/>
    <rect x="292" y="454" width="68" height="22" rx="5" fill="{o}" stroke="{sh}" stroke-width="2" transform="rotate(24 326 465)"/>
    <text x="114" y="469" font-family="Inter" font-weight="800" font-size="10" fill="{a}" text-anchor="middle" transform="rotate(-24 114 465)">214</text>
    <text x="326" y="469" font-family="Inter" font-weight="800" font-size="10" fill="{a}" text-anchor="middle" transform="rotate(24 326 465)">214</text>
    <path d="M172 446 L160 482 L198 470 L186 454 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M268 446 L280 482 L242 470 L254 454 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="248" y="500" width="58" height="18" rx="3" fill="{a}"/>
    <text x="277" y="513" font-family="Inter" font-weight="800" font-size="10" fill="{v}" text-anchor="middle" letter-spacing="1.5">POLICE</text>
    <rect x="252" y="526" width="50" height="14" rx="2" fill="#2C2F36"/>
    <text x="277" y="536.5" font-family="Inter" font-weight="800" font-size="8.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">REID</text>
    <rect x="200" y="508" width="40" height="40" rx="6" fill="#0C0D10" stroke="#3A3E46" stroke-width="2"/>
    <circle cx="220" cy="526" r="9" fill="#2A3A55" stroke="#5A6680" stroke-width="2"/><circle cx="217" cy="523" r="2.5" fill="#FFFFFF" opacity="0.6"/><circle cx="233" cy="514" r="2.2" fill="#E04040"/>
    <rect x="146" y="508" width="28" height="50" rx="5" fill="#141518" stroke="#3A3E46" stroke-width="1.5"/><rect x="164" y="486" width="5" height="24" rx="2" fill="#141518"/>
    <rect x="151" y="516" width="18" height="10" rx="1.5" fill="#6FA8C9"/>{''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#4A4E56"/>' for x in (154, 160, 166) for y in (536, 543, 550))}
    <path d="M152 558 C146 568 158 572 150 582 C144 590 156 594 150 604" stroke="#141518" stroke-width="3" fill="none"/>
    <rect x="134" y="608" width="52" height="32" rx="4" fill="{vs}"/><rect x="254" y="608" width="52" height="32" rx="4" fill="{vs}"/>
    <path d="M134 618 L186 618 M254 618 L306 618" stroke="#2C2F36" stroke-width="2"/>"""
    if c["outfit_style"] == "pilot_shirt":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; nv = c["navy"]; ns = c["navy_shade"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        ep = ''.join(f'<rect x="{x}" y="{y}" width="5" height="22" rx="1" fill="{a}" transform="rotate({r} {cx} {cy})"/>' for x0, r, cx, cy in ((112, -62, 138, 470), (304, 62, 302, 470)) for x, y in ((x0+8, 459), (x0+16, 459), (x0+24, 459)))
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.6"/>
    <path d="M220 470 L220 640" stroke="{sh}" stroke-width="2.5"/>
    {''.join(f'<circle cx="214" cy="{y}" r="3" fill="#E4E8EE" stroke="{sh}" stroke-width="1"/>' for y in (560, 600))}
    <rect x="88" y="458" width="64" height="24" rx="5" fill="{nv}" transform="rotate(-24 120 470)"/>
    <rect x="288" y="458" width="64" height="24" rx="5" fill="{nv}" transform="rotate(24 320 470)"/>
    <g transform="rotate(-24 120 470)">{''.join(f'<rect x="{x}" y="461" width="4.5" height="18" rx="1" fill="{a}"/>' for x in (112, 120, 128))}<circle cx="96" cy="470" r="3.5" fill="{a}"/></g>
    <g transform="rotate(24 320 470)">{''.join(f'<rect x="{x}" y="461" width="4.5" height="18" rx="1" fill="{a}"/>' for x in (308, 316, 324))}<circle cx="344" cy="470" r="3.5" fill="{a}"/></g>
    <path d="M208 470 L232 470 L238 490 L226 498 L214 498 L202 490 Z" fill="{nv}"/>
    <path d="M214 498 L226 498 L236 600 L220 618 L204 600 Z" fill="{nv}"/>
    <path d="M216 512 L234 530 M210 540 L234 564 M208 572 L232 596" stroke="{ns}" stroke-width="3" opacity="0.8"/>
    <rect x="206" y="560" width="28" height="5" rx="1.5" fill="{a}"/>
    <path d="M174 444 L156 492 L212 478 L190 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M266 444 L284 492 L228 478 L250 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="128" y="548" width="58" height="56" rx="4" fill="{o}" stroke="{sh}" stroke-width="2.5"/><path d="M126 546 L188 546 L186 566 L157 572 L128 566 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="254" y="548" width="58" height="56" rx="4" fill="{o}" stroke="{sh}" stroke-width="2.5"/><path d="M252 546 L314 546 L312 566 L283 572 L254 566 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="140" y="534" width="5" height="22" rx="2" fill="{nv}"/><rect x="140" y="532" width="5" height="4" rx="1" fill="{a}"/>
    <path d="M256 528 Q270 520 283 528 Q296 520 310 528 L298 532 L283 530 L268 532 Z" fill="{a}"/><circle cx="283" cy="528" r="5" fill="{a}" stroke="{nv}" stroke-width="1.5"/>
    <rect x="132" y="510" width="50" height="16" rx="3" fill="{nv}"/>
    <text x="157" y="522" font-family="Inter" font-weight="800" font-size="9.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">INES</text>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "salon_smock":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; ap = c["apron"]; aps = c["apron_shade"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.5"/>
    <path d="M184 452 Q220 476 256 452" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M176 500 L194 456 M264 500 L246 456" stroke="{ap}" stroke-width="11" stroke-linecap="round"/>
    <path d="M150 640 L152 528 Q154 500 178 496 L262 496 Q286 500 288 528 L290 640 Z" fill="{ap}"/>
    <path d="M152 528 Q154 500 178 496 L262 496 Q286 500 288 528" stroke="#4A4850" stroke-width="2" fill="none" stroke-dasharray="3 3"/>
    <rect x="151" y="578" width="138" height="9" fill="{aps}"/>
    <rect x="184" y="508" width="50" height="18" rx="4" fill="#F6EDE3"/><rect x="184" y="508" width="6" height="18" rx="2" fill="{a}"/>
    <text x="212" y="521" font-family="Inter" font-weight="800" font-size="10" fill="{ap}" text-anchor="middle" letter-spacing="1">MAYA</text>
    <rect x="248" y="504" width="7" height="24" rx="2.5" fill="{a}" transform="rotate(-8 251 516)"/><rect x="260" y="506" width="7" height="24" rx="2.5" fill="{o}" transform="rotate(6 263 518)"/>
    <circle cx="240" cy="590" r="8" fill="none" stroke="#C9CED4" stroke-width="3.5"/><circle cx="256" cy="594" r="8" fill="none" stroke="#C9CED4" stroke-width="3.5"/>
    <rect x="270" y="580" width="7" height="34" rx="2" fill="{a}"/><rect x="264" y="580" width="5" height="12" rx="1" fill="{a}" opacity="0.7"/>
    <rect x="228" y="600" width="54" height="40" rx="4" fill="{aps}"/><path d="M228 600 L282 600" stroke="#4A4850" stroke-width="2" stroke-dasharray="3 3"/>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "coveralls":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["tee"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.5"/>
    <path d="M104 480 C120 500 128 520 130 548 M336 480 C320 500 312 520 310 548" stroke="{sh}" stroke-width="3" fill="none"/>
    <path d="M186 452 Q220 470 254 452 L224 512 L216 512 Z" fill="{t}"/>
    <path d="M220 512 L220 640" stroke="{sh}" stroke-width="5"/><path d="M220 512 L220 640" stroke="#C9CED4" stroke-width="2" stroke-dasharray="1.5 2.5"/>
    <rect x="215" y="512" width="10" height="16" rx="2" fill="#C9CED4"/>
    <path d="M174 444 L150 492 L190 500 L216 512 L186 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M266 444 L290 492 L250 500 L224 512 L254 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M158 486 L188 496" stroke="{a}" stroke-width="3" stroke-linecap="round"/><path d="M282 486 L252 496" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
    <rect x="116" y="540" width="62" height="58" rx="4" fill="{o}" stroke="{sh}" stroke-width="2.5"/><path d="M114 540 L180 540 L178 560 L116 560 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="262" y="540" width="62" height="58" rx="4" fill="{o}" stroke="{sh}" stroke-width="2.5"/><path d="M260 540 L326 540 L324 560 L262 560 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="128" y="520" width="6" height="30" rx="2" fill="#22262B"/><rect x="128" y="518" width="6" height="5" rx="2" fill="#C9CED4"/>
    <rect x="140" y="510" width="5" height="40" rx="2" fill="#E2C33A"/><rect x="141" y="504" width="3" height="8" fill="#9AA3AC"/>
    <path d="M160 556 C156 580 168 596 160 620 L176 622 C182 600 172 582 174 556 Z" fill="#C2342C"/><path d="M164 576 L172 574 M163 596 L171 596" stroke="#9E2822" stroke-width="2"/>
    <ellipse cx="293" cy="516" rx="26" ry="14" fill="#F4F2EC" stroke="{a}" stroke-width="3"/>
    <text x="293" y="520" font-family="Inter" font-weight="800" font-size="11" fill="{o}" text-anchor="middle" letter-spacing="1">JAS</text>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "cord_overshirt":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; tp = c["top"]; nv = c["stripe"]; tl = c["earrings_stud"]
        torso = "M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z"
        tee = "M180 450 Q220 476 260 450 L252 640 L188 640 Z"
        return f"""
    <defs><clipPath id="cordT"><path d="{torso}"/></clipPath><clipPath id="bret"><path d="{tee}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#cordT)">""" + "".join(f'<path d="M{x} 440 L{x} 640" stroke="{sh}" stroke-width="1.6" opacity="0.45"/>' for x in range(40, 404, 8)) + f"""</g>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.45"/>
    <path d="{tee}" fill="{tp}"/>
    <g clip-path="url(#bret)">""" + "".join(f'<rect x="170" y="{y}" width="100" height="8" fill="{nv}"/>' for y in range(486, 640, 20)) + f"""</g>
    <path d="M180 450 Q220 476 260 450" stroke="#D8CFBF" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M188 520 L186 640 M252 520 L254 640" stroke="{sh}" stroke-width="3"/>
    <path d="M176 444 C164 464 152 482 144 500 L180 510 C182 490 184 470 186 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M264 444 C276 464 288 482 296 500 L260 510 C258 490 256 470 254 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M180 510 L188 524 M260 510 L252 524" stroke="{sh}" stroke-width="2.5" stroke-linecap="round"/>
    <rect x="104" y="548" width="54" height="52" rx="4" fill="{o}" stroke="{sh}" stroke-width="2.5"/><path d="M102 548 L160 548 L158 566 L104 566 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <rect x="282" y="548" width="54" height="52" rx="4" fill="{o}" stroke="{sh}" stroke-width="2.5"/><path d="M280 548 L338 548 L336 566 L282 566 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <circle cx="131" cy="560" r="3.2" fill="#E9D9C2"/><circle cx="309" cy="560" r="3.2" fill="#E9D9C2"/>
    <rect x="292" y="520" width="34" height="18" rx="9" fill="{tl}"/><path d="M300 538 L298 545 L307 538 Z" fill="{tl}"/>
    <text x="309" y="532.5" font-family="Inter" font-weight="800" font-size="8" fill="#FFFFFF" text-anchor="middle">Hallo</text>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "bow_blouse":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 466 268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{sh}" opacity="0.6"/>
    <path d="M70 640 C74 590 86 560 104 532 M370 640 C366 590 354 560 336 532" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M150 520 Q160 580 154 640 M290 520 Q280 580 286 640 M120 560 Q132 600 128 640 M320 560 Q308 600 312 640" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.07" stroke-linecap="round"/>
    <path d="M176 448 Q220 470 264 448" stroke="{sh}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M220 490 L220 640" stroke="{sh}" stroke-width="2.5"/>
    """ + "".join(f'<circle cx="226" cy="{y}" r="3.2" fill="#F4F1E6"/>' for y in (548, 584, 620)) + f"""
    <path d="M208 470 C200 500 188 540 180 566 L196 570 C204 540 212 506 216 476 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M232 470 C242 500 256 534 266 556 L250 562 C242 534 230 504 224 476 Z" fill="{o}" stroke="{sh}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M220 470 C196 448 168 452 172 474 C176 494 204 486 220 470 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M220 470 C244 448 272 452 268 474 C264 494 236 486 220 470 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M182 468 Q196 466 210 472 M258 468 Q244 466 230 472" stroke="{sh}" stroke-width="2" fill="none" opacity="0.8"/>
    <path d="M180 462 Q190 456 202 460" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.18" stroke-linecap="round"/>
    <ellipse cx="220" cy="472" rx="11" ry="10" fill="{o}" stroke="{sh}" stroke-width="3"/><path d="M215 467 Q220 464 225 467" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.2"/>
    <g transform="translate(300 530) rotate(18)"><path d="M0 -16 Q12 -6 0 16 Q-12 -6 0 -16 Z" fill="{a}"/><path d="M0 -12 L0 18" stroke="#9A6E1E" stroke-width="1.8"/>
    <path d="M0 -2 L5 -7 M0 6 L-5 1" stroke="#9A6E1E" stroke-width="1.4" stroke-linecap="round"/><circle cx="0" cy="-16" r="2.2" fill="#F4E3B4"/></g>"""
    if c["outfit_style"] == "waistcoat":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; sr = c["shirt"]; ss = c["shirt_shade"]; bw = c["bow"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{sr}"/>
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L116 640 Z M404 640 L404 560 C400 520 370 492 336 480 L324 640 Z" fill="{ss}" opacity="0.7"/>
    <path d="M70 640 C74 590 86 560 104 530 M370 640 C366 590 354 560 336 530" stroke="{ss}" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="M112 486 C140 462 166 452 184 450 L216 560 L216 640 L110 640 C114 590 114 530 112 486 Z" fill="{o}"/>
    <path d="M328 486 C300 462 274 452 256 450 L224 560 L224 640 L330 640 C326 590 326 530 328 486 Z" fill="{o}"/>
    <path d="M184 450 L216 560 L216 640" stroke="{sh}" stroke-width="5" fill="none"/><path d="M256 450 L224 560 L224 640" stroke="{sh}" stroke-width="5" fill="none"/>
    <path d="M120 500 C150 520 160 560 158 640 M320 500 C290 520 280 560 282 640" stroke="#FFFFFF" stroke-width="12" opacity="0.05" fill="none"/>
    """ + "".join(f'<circle cx="230" cy="{y}" r="4.2" fill="{a}"/><circle cx="231" cy="{y-1}" r="1.4" fill="#FFFFFF" opacity="0.6"/>' for y in (578, 604, 630)) + f"""
    <path d="M150 588 L186 584 M254 584 L290 588" stroke="{sh}" stroke-width="3.5" stroke-linecap="round"/>
    <path d="M220 474 L220 560" stroke="{ss}" stroke-width="2"/>
    <path d="M180 440 L220 470 L204 492 L174 452 Z" fill="{sr}" stroke="{ss}" stroke-width="2"/><path d="M260 440 L220 470 L236 492 L266 452 Z" fill="{sr}" stroke="{ss}" stroke-width="2"/>
    <path d="M220 474 L194 460 L190 488 Z M220 474 L246 460 L250 488 Z" fill="{bw}"/>
    <path d="M196 466 L204 476 M244 466 L236 476" stroke="#FFFFFF" stroke-width="1.5" opacity="0.2"/>
    <rect x="212" y="466" width="16" height="16" rx="4" fill="{bw}"/><rect x="214" y="468" width="5" height="12" rx="2" fill="#FFFFFF" opacity="0.12"/>
    <rect x="254" y="510" width="66" height="24" rx="4" fill="{a}" transform="rotate(-6 287 523)"/>
    <rect x="258" y="514" width="58" height="16" rx="2" fill="#F4ECDD" transform="rotate(-6 287 523)"/>
    <text x="287" y="527" font-family="Inter" font-weight="800" font-size="6.5" fill="{sh}" text-anchor="middle" letter-spacing="0.4" transform="rotate(-6 287 523)">FRONT DESK</text>
    <path d="M142 520 L162 540 M162 520 L142 540" stroke="{a}" stroke-width="3.2" stroke-linecap="round"/>
    <circle cx="142" cy="520" r="3.4" fill="none" stroke="{a}" stroke-width="2"/><circle cx="162" cy="520" r="3.4" fill="none" stroke="{a}" stroke-width="2"/><path d="M160 538 L164 534 M144 538 L140 534" stroke="{a}" stroke-width="2.4" stroke-linecap="round"/>"""
    if c["outfit_style"] == "softshell_gilet":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; sc = c["shirt"]; ss = c["shirt_shade"]; ck = c["check"]
        checks = (''.join(f'<rect x="{x}" y="440" width="4" height="200" fill="{ck}" opacity="0.35"/>' for x in range(30, 420, 18))
                  + ''.join(f'<rect x="0" y="{y}" width="440" height="4" fill="{ck}" opacity="0.35"/>' for y in range(452, 640, 18))
                  + ''.join(f'<rect x="{x}" y="440" width="1.5" height="200" fill="{ss}" opacity="0.6"/>' for x in range(39, 420, 18)))
        return f"""
    <defs><clipPath id="sg"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath>
    <clipPath id="sgp"><path d="M108 472 C138 454 166 446 180 446 L212 522 L212 640 L102 640 C106 600 108 540 108 472 Z M332 472 C302 454 274 446 260 446 L228 522 L228 640 L338 640 C334 600 332 540 332 472 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{sc}"/>
    <g clip-path="url(#sg)">{checks}
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L118 640 Z M404 640 L404 560 C400 520 370 492 336 480 L322 640 Z" fill="{ss}" opacity="0.55"/>
    <path d="M108 472 C138 454 166 446 180 446 L212 522 L212 640 L102 640 C106 600 108 540 108 472 Z" fill="{o}"/>
    <path d="M332 472 C302 454 274 446 260 446 L228 522 L228 640 L338 640 C334 600 332 540 332 472 Z" fill="{o}"/>
    </g>
    <g clip-path="url(#sgp)"><path d="M100 600 L214 600 M226 600 L340 600" stroke="{sh}" stroke-width="3"/>
    <path d="M110 470 C130 470 150 500 160 640 M330 470 C310 470 290 500 280 640" stroke="#FFFFFF" stroke-width="10" opacity="0.06" fill="none"/></g>
    <path d="M190 446 L220 486 L250 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M186 444 L206 484 L220 470 Z M254 444 L234 484 L220 470 Z" fill="{sc}" stroke="{ss}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M220 474 L220 640" stroke="{ss}" stroke-width="2"/>
    <path d="M180 446 L212 522 L212 640" stroke="{sh}" stroke-width="5" fill="none"/><path d="M260 446 L228 522 L228 640" stroke="{sh}" stroke-width="5" fill="none"/>
    <path d="M212 522 L212 640" stroke="#C9CED4" stroke-width="2.5" stroke-dasharray="1.5 2.5"/>
    <rect x="207" y="524" width="10" height="16" rx="2" fill="#C9CED4"/>
    <path d="M174 446 Q168 470 172 490 M266 446 Q272 470 268 490" stroke="{sh}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M128 556 L180 548" stroke="{sh}" stroke-width="3"/><path d="M260 556 L312 548" stroke="{sh}" stroke-width="3"/>
    <rect x="130" y="502" width="30" height="7" rx="2" fill="{a}"/>
    <rect x="258" y="494" width="44" height="40" rx="4" fill="{ss}"/><path d="M258 502 L302 502" stroke="{sc}" stroke-width="2"/>
    <rect x="268" y="480" width="6" height="26" rx="2" fill="#2A3544"/><rect x="268" y="478" width="6" height="5" rx="2" fill="{a}"/>
    <rect x="280" y="484" width="5" height="22" rx="2" fill="#D8432F"/>
    <circle cx="246" cy="566" r="9" fill="#2A3544"/><circle cx="246" cy="566" r="4" fill="#8A939C"/>
    <path d="M246 575 L250 588" stroke="#2A3544" stroke-width="1.6"/>
    <rect x="234" y="588" width="34" height="44" rx="4" fill="#FFFFFF" stroke="#8A939C" stroke-width="1.5"/><rect x="234" y="588" width="34" height="10" rx="3" fill="{a}"/>
    <circle cx="251" cy="610" r="7" fill="{c["skin"]}"/><path d="M245 606 Q251 599 257 606" stroke="{c["hair"]}" stroke-width="3.5" fill="none"/><rect x="240" y="621" width="22" height="2.5" rx="1" fill="#2B2F3A"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{ss}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{ss}" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "store_tabard":
        o = c["outfit"]; sh = c["outfit_shade"]; t = c["top"]; ts = c["top_shade"]; st = c["stripe"]; a = c["accent"]
        stripes = ''.join(f'<rect x="0" y="{y}" width="440" height="5" fill="{st}"/>' for y in range(470, 640, 16))
        return f"""
    <defs><clipPath id="tbtop"><path d="M36 640 C36 524 88 464 172 446 Q220 474 268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 474 268 446 C352 464 404 524 404 640 Z" fill="{t}"/>
    <g clip-path="url(#tbtop)">{stripes}</g>
    <path d="M176 448 Q220 478 264 448" stroke="{ts}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M70 640 C74 590 86 560 104 540 M370 640 C366 590 354 560 336 540" stroke="{ts}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M150 452 L182 446 Q220 492 258 446 L290 452 C300 520 304 580 308 640 L132 640 C136 580 140 520 150 452 Z" fill="{o}"/>
    <path d="M182 446 Q220 492 258 446" stroke="{sh}" stroke-width="5" fill="none"/>
    <path d="M150 452 C140 520 136 580 132 640 M290 452 C300 520 304 580 308 640" stroke="{sh}" stroke-width="4" fill="none"/>
    <path d="M136 560 L104 566 L106 578 L136 572 Z M304 560 L336 566 L334 578 L304 572 Z" fill="{sh}"/>
    <rect x="166" y="508" width="62" height="34" rx="6" fill="#FFFFFF" stroke="{sh}" stroke-width="2"/>
    <circle cx="180" cy="525" r="8" fill="{a}"/><path d="M176 527 Q180 518 186 521 Q182 528 176 527 Z" fill="#FFFFFF"/>
    <text x="208" y="523" font-family="Inter" font-weight="800" font-size="9.5" fill="{sh}" text-anchor="middle">ASK</text>
    <text x="208" y="535" font-family="Inter" font-weight="800" font-size="9.5" fill="{sh}" text-anchor="middle">ME</text>
    <rect x="232" y="570" width="58" height="46" rx="4" fill="{sh}"/><path d="M232 578 L290 578" stroke="{o}" stroke-width="2" stroke-dasharray="3 3"/>
    <rect x="244" y="552" width="6" height="30" rx="2" fill="#263452"/><rect x="244" y="550" width="6" height="6" rx="2" fill="{a}"/>
    <rect x="256" y="560" width="24" height="18" rx="3" fill="#FFF7D6"/><rect x="259" y="565" width="16" height="2" fill="#8A929B"/><rect x="259" y="570" width="11" height="2" fill="#8A929B"/>"""
    if c["outfit_style"] == "pinafore":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["top"]; s = c["stripe"]
        stripes = ''.join(f'<rect x="0" y="{y}" width="440" height="7" fill="{s}"/>' for y in range(462, 640, 18))
        cord = ''.join(f'<path d="M{x} 504 L{x + (x-220)*0.06:.1f} 640" stroke="{sh}" stroke-width="1.6" opacity="0.5"/>' for x in range(162, 280, 8))
        return f"""
    <defs><clipPath id="pinclip"><path d="M36 640 C36 524 88 464 172 446 Q220 474 268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 474 268 446 C352 464 404 524 404 640 Z" fill="{t}"/>
    <g clip-path="url(#pinclip)">{stripes}</g>
    <path d="M176 448 Q220 480 264 448" stroke="{s}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M70 640 C74 590 86 560 104 540 M370 640 C366 590 354 560 336 540" stroke="#000000" stroke-width="4" fill="none" opacity="0.18" stroke-linecap="round"/>
    <path d="M150 504 L290 504 L302 640 L138 640 Z" fill="{o}"/>
    {cord}
    <path d="M150 504 L290 504" stroke="{sh}" stroke-width="5"/>
    <path d="M160 506 L150 450 L170 446 L178 506 Z" fill="{o}"/><path d="M280 506 L290 450 L270 446 L262 506 Z" fill="{o}"/>
    <circle cx="168" cy="512" r="6" fill="#E0B85A" stroke="{sh}" stroke-width="1.5"/><circle cx="272" cy="512" r="6" fill="#E0B85A" stroke="{sh}" stroke-width="1.5"/>
    <rect x="186" y="560" width="68" height="50" rx="6" fill="{sh}"/><path d="M186 568 L254 568" stroke="{o}" stroke-width="2" stroke-dasharray="3 3"/>
    <rect x="236" y="540" width="6" height="34" rx="2" fill="#F2C14E" transform="rotate(8 239 557)"/><path d="M236 540 L239 532 L242 540 Z" fill="#E9C9A0" transform="rotate(8 239 557)"/>
    <g transform="translate(196 576)"><path d="M0 4 Q10 0 20 4 L20 22 Q10 18 0 22 Z" fill="{a}"/><path d="M20 4 Q30 0 40 4 L40 22 Q30 18 20 22 Z" fill="#3E9BAA"/><path d="M20 4 L20 22" stroke="#FFFFFF" stroke-width="1.5"/></g>
    <path d="M196 458 L214 538 M244 458 L226 538" stroke="{a}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <rect x="216" y="534" width="8" height="8" rx="2" fill="#B8BEC6"/>"""
    if c["outfit_style"] == "denim_jacket":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["tee"]; ts = c["tee_shade"]
        st = 'stroke="#C98A4B" stroke-width="1.6" stroke-dasharray="4 3" fill="none" opacity="0.85"'
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 474 268 446 C352 464 404 524 404 640 Z" fill="{t}"/>
    <path d="M178 448 Q220 478 262 448" stroke="{ts}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <rect x="186" y="520" width="68" height="52" rx="8" fill="#22252E"/>
    <path d="M200 534 L200 558 L222 546 Z" fill="{a}"/>
    """ + "".join(f'<path d="M{x} {546 - h} L{x} {546 + h}" stroke="#ECE6DA" stroke-width="2.2" stroke-linecap="round"/>' for x, h in [(230, 4), (235, 9), (240, 6), (245, 11), (250, 3)]) + f"""
    <path d="M36 640 C36 524 88 464 164 442 L184 470 L196 640 Z" fill="{o}"/>
    <path d="M404 640 C404 524 352 464 276 442 L256 470 L244 640 Z" fill="{o}"/>
    <path d="M164 442 L148 478 L178 488 L184 470 Z" fill="{sh}"/><path d="M276 442 L292 478 L262 488 L256 470 Z" fill="{sh}"/>
    <path d="M150 476 L178 486 M290 476 L262 486" {st}/>
    <path d="M184 470 L196 640 M256 470 L244 640" stroke="{sh}" stroke-width="4"/>
    <path d="M188 480 L199 640 M252 480 L241 640" {st}/>
    <rect x="100" y="512" width="54" height="44" rx="5" fill="{o}" stroke="{sh}" stroke-width="3"/><path d="M100 512 L154 512 L150 528 L127 534 L104 528 Z" fill="{sh}"/>
    <path d="M106 530 L127 536 L148 530 M106 552 L148 552" {st}/>
    <rect x="286" y="512" width="54" height="44" rx="5" fill="{o}" stroke="{sh}" stroke-width="3"/>
    <rect x="300" y="496" width="26" height="30" rx="4" fill="{a}"/><rect x="306" y="502" width="14" height="4" rx="2" fill="#FFFFFF" opacity="0.8"/><circle cx="313" cy="516" r="3" fill="#FFFFFF" opacity="0.7"/>
    <path d="M286 512 L340 512 L336 528 L313 534 L290 528 Z" fill="{sh}"/>
    <path d="M292 530 L313 536 L334 530 M292 552 L334 552" {st}/>
    <circle cx="127" cy="530" r="3.5" fill="#B8A27A"/><circle cx="313" cy="530" r="3.5" fill="#B8A27A"/>
    <circle cx="190" cy="560" r="4" fill="#B8A27A"/><circle cx="193" cy="610" r="4" fill="#B8A27A"/>
    <path d="M60 600 L124 600 M316 600 L380 600" {st}/>
    <path d="M70 640 C74 590 86 560 104 540 M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "double_breasted":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; sl = c["shell"]; ss = c["shell_shade"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M174 446 Q220 486 266 446 L252 560 L188 560 Z" fill="{sl}"/>
    <path d="M178 450 Q220 488 262 450" stroke="{ss}" stroke-width="4" fill="none"/>
    <path d="M196 470 Q220 488 244 470" stroke="{a}" stroke-width="2.5" fill="none"/><rect x="212" y="480" width="16" height="6" rx="3" fill="{a}"/>
    <path d="M172 446 L140 512 L178 540 L236 640 L180 640 L118 520 Z" fill="{sh}"/>
    <path d="M268 446 L300 512 L262 540 L250 600 L262 640 L322 520 Z" fill="{sh}"/>
    <path d="M172 446 L140 512 L178 540 L240 640 L250 640 L258 560 L188 548 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M268 446 L300 512 L262 540 L258 560 L268 452 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M188 548 L258 560 L240 640" stroke="{sh}" stroke-width="3" fill="none"/>
    """ + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{a}"/><circle cx="{x}" cy="{y}" r="2.2" fill="#8A6420"/>' for x, y in [(206, 580), (270, 580), (206, 618), (270, 618)]) + f"""
    <path d="M300 540 L340 534" stroke="{sh}" stroke-width="4" stroke-linecap="round"/>
    <path d="M100 560 L138 552" stroke="{sh}" stroke-width="4" stroke-linecap="round"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "event_blazer":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["tee"]; ts = c["tee_shade"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 Q220 470 268 446 C352 464 404 524 404 640 Z" fill="{t}"/>
    <path d="M178 448 Q220 478 262 448" stroke="{ts}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M36 640 C36 524 88 464 166 444 L196 540 L186 640 Z" fill="{o}"/>
    <path d="M404 640 C404 524 352 464 274 444 L244 540 L254 640 Z" fill="{o}"/>
    <path d="M166 444 L150 476 L176 486 L160 500 L196 548 Z" fill="{sh}"/>
    <path d="M274 444 L290 476 L264 486 L280 500 L244 548 Z" fill="{sh}"/>
    <path d="M166 444 L196 548 M274 444 L244 548" stroke="#0F3A3A" stroke-width="2" opacity="0.6"/>
    <path d="M104 540 C88 566 76 600 72 640 M336 540 C352 566 364 600 368 640" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M300 520 L340 512 L342 518 L302 526 Z" fill="{sh}"/><path d="M306 516 L314 504 L320 515 L328 503 L334 514" fill="#F7F1E6" stroke="#F7F1E6" stroke-width="2"/>
    <circle cx="186" cy="600" r="5" fill="#0F3A3A"/>
    <path d="M180 452 L210 552 M260 452 L230 552" stroke="{a}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <rect x="200" y="548" width="40" height="8" rx="3" fill="#B8BEC8"/>
    <rect x="190" y="554" width="60" height="78" rx="7" fill="#FFFFFF" stroke="#D5D9E0" stroke-width="2"/>
    <rect x="190" y="554" width="60" height="20" rx="7" fill="{a}"/><rect x="190" y="566" width="60" height="8" fill="{a}"/>
    <text x="220" y="569" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.5">CREW</text>
    <circle cx="220" cy="592" r="11" fill="{c["skin"]}"/><path d="M206 616 Q220 600 234 616 Z" fill="{o}"/>
    <rect x="202" y="620" width="36" height="4" rx="2" fill="#6A6276"/>
    <g transform="rotate(-7 116 600)"><rect x="70" y="548" width="92" height="100" rx="8" fill="#2B2F3A"/><rect x="76" y="554" width="80" height="88" rx="3" fill="#F7F7FA"/>
    <rect x="80" y="558" width="72" height="12" rx="2" fill="{o}"/><text x="116" y="567" font-family="Inter" font-weight="800" font-size="7.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">RUN OF SHOW</text>
    """ + "".join(f'<text x="82" y="{582 + i*13}" font-family="Inter" font-weight="700" font-size="7" fill="#4A4458">{tm}</text><rect x="106" y="{577 + i*13}" width="{w}" height="4" rx="2" fill="{col}"/>'
                  for i, (tm, w, col) in enumerate([("09:00", 40, "#9AA6A4"), ("10:30", 32, a), ("12:30", 44, "#9AA6A4"), ("14:00", 36, "#9AA6A4"), ("17:00", 28, "#9AA6A4")])) + """
    <path d="M80 588 L152 588" stroke="#E4E0EA" stroke-width="0.8"/></g>"""
    if c["outfit_style"] == "bomber":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; rb = c["rib"]; rs = c["rib_stripe"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["tee"]}"/>
    <path d="M176 450 Q220 492 264 450" stroke="{c["tee_shade"]}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <rect x="202" y="560" width="36" height="36" rx="10" fill="{a}"/><path d="M212 572 Q212 566 220 566 Q228 566 228 573 Q228 578 220 580 L220 585" stroke="#FFFFFF" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="220" cy="590" r="2.2" fill="#FFFFFF"/>
    <path d="M36 640 C36 524 88 464 166 444 L182 452 C190 500 194 560 192 640 Z" fill="{o}"/>
    <path d="M404 640 C404 524 352 464 274 444 L258 452 C250 500 246 560 248 640 Z" fill="{o}"/>
    <path d="M150 470 C160 520 168 580 170 640" stroke="{sh}" stroke-width="5" fill="none" opacity="0.7" stroke-linecap="round"/>
    <path d="M290 470 C280 520 272 580 270 640" stroke="{sh}" stroke-width="5" fill="none" opacity="0.7" stroke-linecap="round"/>
    <path d="M104 540 C88 566 76 600 72 640 M336 540 C352 566 364 600 368 640" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M190 456 C194 520 196 580 194 640 M250 456 C246 520 244 580 246 640" stroke="#C9CED6" stroke-width="3" fill="none" stroke-dasharray="3 3"/>
    <path d="M150 446 Q178 444 192 462" stroke="{rb}" stroke-width="13" fill="none" stroke-linecap="round"/>
    <path d="M290 446 Q262 444 248 462" stroke="{rb}" stroke-width="13" fill="none" stroke-linecap="round"/>
    <path d="M152 446 Q178 444 191 461 M288 446 Q262 444 249 461" stroke="{rs}" stroke-width="2.5" fill="none"/>
    <path d="M110 520 L150 512 L152 528 L112 536 Z" fill="{sh}" opacity="0.9"/><path d="M114 522 L146 516" stroke="{rs}" stroke-width="2"/>
    <g transform="rotate(8 306 598)"><rect x="282" y="556" width="48" height="86" rx="9" fill="#1F2A3A"/><rect x="287" y="566" width="38" height="70" rx="3" fill="#FFFFFF"/>
    <rect x="291" y="570" width="30" height="7" rx="2" fill="{a}"/>
    <rect x="292" y="583" width="6" height="6" rx="1.5" fill="none" stroke="#2F7A4A" stroke-width="1.5"/><path d="M293 586 L295 588 L298 584" stroke="#2F7A4A" stroke-width="1.5" fill="none"/><rect x="301" y="584" width="18" height="3" rx="1.5" fill="#9AA6A4"/>
    <rect x="292" y="594" width="6" height="6" rx="1.5" fill="none" stroke="#9AA6A4" stroke-width="1.5"/><rect x="301" y="595" width="14" height="3" rx="1.5" fill="#9AA6A4"/>
    <rect x="292" y="605" width="6" height="6" rx="1.5" fill="none" stroke="#9AA6A4" stroke-width="1.5"/><rect x="301" y="606" width="16" height="3" rx="1.5" fill="#9AA6A4"/>
    <circle cx="316" cy="626" r="5" fill="{rs}"/><circle cx="306" cy="626" r="5" fill="#9FE2BF"/></g>"""
    if c["outfit_style"] == "interview_suit":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; sr = c["shirt"]; ss = c["shirt_shade"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M176 444 L220 640 L264 444 L220 468 Z" fill="{sr}"/>
    <path d="M180 440 L220 468 L204 492 L174 452 Z" fill="{sr}" stroke="{ss}" stroke-width="2"/><path d="M260 440 L220 468 L236 492 L266 452 Z" fill="{sr}" stroke="{ss}" stroke-width="2"/>
    <path d="M210 468 L230 468 L226 482 L214 482 Z" fill="{a}"/>
    <path d="M214 482 L226 482 L234 590 L220 606 L206 590 Z" fill="{a}"/>
    """ + "".join(f'<path d="M{214 - i*0.4:.1f} {492 + i*12} L{226 + i*0.4:.1f} {492 + i*12}" stroke="#000000" stroke-width="1.5" opacity="0.18"/>' for i in range(9)) + f"""
    <path d="M172 446 L144 514 L186 548 L212 640 L168 640 L118 520 Z" fill="{sh}"/>
    <path d="M268 446 L296 514 L254 548 L228 640 L272 640 L322 520 Z" fill="{sh}"/>
    <path d="M172 446 L144 514 L186 548 L214 610 L178 452 Z" fill="{o}" stroke="{sh}" stroke-width="3"/>
    <path d="M268 446 L296 514 L254 548 L226 610 L262 452 Z" fill="{o}" stroke="{sh}" stroke-width="3"/>
    <circle cx="220" cy="624" r="5" fill="{sh}"/>
    <path d="M282 556 L330 552" stroke="{sh}" stroke-width="4" stroke-linecap="round"/>
    <path d="M290 556 L298 540 L306 548 L314 538 L322 554 Z" fill="#FFFFFF"/>
    <rect x="160" y="500" width="12" height="4" rx="2" fill="#C9A227" transform="rotate(-24 166 502)"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "hi_vis_vest":
        o = c["outfit"]; sh = c["outfit_shade"]; v = c["vest"]; vs = c["vest_shade"]; rf = c["reflect"]
        L = "M150 452 L194 470 L204 640 L94 640 C98 560 112 500 150 452 Z"
        R = "M290 452 L246 470 L236 640 L346 640 C342 560 328 500 290 452 Z"
        return f"""
    <defs><clipPath id="hv"><path d="{L} {R}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M182 448 Q220 486 258 448 Q252 470 220 482 Q188 470 182 448 Z" fill="{sh}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="{L}" fill="{v}"/><path d="{R}" fill="{v}"/>
    <g clip-path="url(#hv)">
      <rect x="80" y="548" width="280" height="16" fill="{rf}"/><rect x="80" y="596" width="280" height="16" fill="{rf}"/>
      <rect x="80" y="554" width="280" height="3" fill="#FFFFFF" opacity="0.7"/><rect x="80" y="602" width="280" height="3" fill="#FFFFFF" opacity="0.7"/>
      <path d="M150 452 L164 458 L150 548 L134 548 Z M290 452 L276 458 L290 548 L306 548 Z" fill="{rf}" opacity="0.9"/>
    </g>
    <path d="M194 470 L204 640 M246 470 L236 640" stroke="{vs}" stroke-width="4"/>
    <path d="M150 452 C112 500 98 560 94 640 M290 452 C328 500 342 560 346 640" stroke="{vs}" stroke-width="4" fill="none"/>
    <rect x="200" y="500" width="6" height="12" rx="2" fill="#8A929B"/>
    <rect x="252" y="496" width="44" height="40" rx="4" fill="{vs}"/>
    <rect x="262" y="470" width="24" height="40" rx="5" fill="#2B2F36"/><rect x="265" y="474" width="18" height="12" rx="2" fill="#5BC0EB"/><rect x="264" y="466" width="20" height="6" rx="2" fill="#E0503A"/>
    <rect x="252" y="496" width="44" height="8" fill="{v}"/>
    <rect x="164" y="508" width="34" height="44" rx="4" fill="#FFFFFF" stroke="#C9D0D8" stroke-width="1.5"/>
    <rect x="164" y="508" width="34" height="9" rx="3" fill="#2E5FA8"/>
    <rect x="170" y="521" width="12" height="14" rx="2" fill="#C8A58A"/><rect x="185" y="523" width="9" height="3" fill="#5B6570"/><rect x="185" y="529" width="7" height="3" fill="#5B6570"/>
    """ + "".join(f'<rect x="{169 + i*3}" y="540" width="{1 + (i % 2)}" height="8" fill="#1A1D24"/>' for i in range(8)) + f"""
    <rect x="178" y="500" width="6" height="10" rx="2" fill="#8A929B"/>"""
    if c["outfit_style"] == "track_jacket":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; t = c["tee"]; ts = c["tee_shade"]; st = c["stripe"]
        return f"""
    <defs><clipPath id="tj"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <g clip-path="url(#tj)">
      <path d="M150 452 C110 470 80 520 66 640" stroke="{st}" stroke-width="7" fill="none"/>
      <path d="M164 450 C124 470 96 524 84 640" stroke="{st}" stroke-width="7" fill="none"/>
      <path d="M290 452 C330 470 360 520 374 640" stroke="{st}" stroke-width="7" fill="none"/>
      <path d="M276 450 C316 470 344 524 356 640" stroke="{st}" stroke-width="7" fill="none"/>
    </g>
    <path d="M186 452 L220 478 L254 452 L248 640 L192 640 Z" fill="{t}"/>
    <path d="M194 450 Q220 474 246 450 Q242 462 220 478 Q198 462 194 450 Z" fill="{ts}"/>
    <path d="M186 452 L192 640 L180 640 C174 580 172 520 172 450 Z" fill="{sh}"/>
    <path d="M254 452 L248 640 L260 640 C266 580 268 520 268 450 Z" fill="{sh}"/>
    <path d="M160 438 L186 448 L200 490 L176 498 Z" fill="{sh}"/><path d="M280 438 L254 448 L240 490 L264 498 Z" fill="{sh}"/>
    <path d="M186 452 L192 640 M254 452 L248 640" stroke="#D9DDE2" stroke-width="2.5"/>
    <rect x="243" y="498" width="7" height="16" rx="2" fill="#D9DDE2"/>
    <path d="M200 470 C204 500 212 520 220 534 M240 470 C236 500 228 520 220 534" stroke="#20242C" stroke-width="3" fill="none"/>
    <circle cx="220" cy="552" r="17" fill="#20242C"/><circle cx="220" cy="552" r="12" fill="#E9EEF2"/><rect x="216" y="530" width="8" height="6" rx="2" fill="#20242C"/>
    <path d="M220 552 L220 544 M220 552 L226 555" stroke="#E0503A" stroke-width="2" stroke-linecap="round"/>
    <path d="M110 520 L134 516 L136 528 L112 532 Z" fill="{a}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "chore_coat":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; co = c["collar"]; hn = c["henley"]; hs = c["henley_shade"]
        stitch = ''.join(f'<path d="M{x} 470 L{x} 640" stroke="{sh}" stroke-width="1.5" opacity="0.35"/>' for x in list(range(64, 176, 16)) + list(range(270, 388, 16)))
        cord = ''.join(f'<path d="M{150+i*5} {438+i*1.2:.0f} L{176+i*4} {500+i*2}" stroke="#3E2818" stroke-width="1.5" opacity="0.5"/>' for i in range(6))
        cord += ''.join(f'<path d="M{290-i*5} {438+i*1.2:.0f} L{264-i*4} {500+i*2}" stroke="#3E2818" stroke-width="1.5" opacity="0.5"/>' for i in range(6))
        return f"""
    <defs><clipPath id="cc"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <g clip-path="url(#cc)">{stitch}</g>
    <path d="M180 448 L220 476 L260 448 L256 640 L184 640 Z" fill="{hn}"/>
    <path d="M190 446 Q220 470 250 446 Q246 460 220 474 Q194 460 190 446 Z" fill="{hs}"/>
    <path d="M208 472 L208 540 L232 540 L232 472" stroke="{hs}" stroke-width="2.5" fill="none"/>
    <circle cx="220" cy="490" r="3" fill="#E9DCC6"/><circle cx="220" cy="508" r="3" fill="#E9DCC6"/><circle cx="220" cy="526" r="3" fill="#E9DCC6"/>
    <path d="M184 452 C176 520 182 590 190 640 L174 640 C164 580 160 520 168 452 Z" fill="{sh}"/>
    <path d="M256 452 C264 520 258 590 250 640 L266 640 C276 580 280 520 272 452 Z" fill="{sh}"/>
    <path d="M146 438 L184 446 L198 506 L170 512 Z" fill="{co}"/><path d="M294 438 L256 446 L242 506 L270 512 Z" fill="{co}"/>
    {cord}
    <rect x="96" y="540" width="56" height="52" rx="4" fill="{sh}"/><path d="M94 534 L154 534 L152 556 L96 556 Z" fill="{o}" stroke="{sh}" stroke-width="2"/>
    <circle cx="124" cy="550" r="3.5" fill="#5A3A26"/>
    <rect x="288" y="540" width="56" height="52" rx="4" fill="{sh}"/><path d="M286 534 L346 534 L344 556 L288 556 Z" fill="{o}" stroke="{sh}" stroke-width="2"/>
    <circle cx="316" cy="550" r="3.5" fill="#5A3A26"/>
    <rect x="302" y="512" width="6" height="30" rx="2" fill="#F2C14E"/><path d="M302 512 L305 504 L308 512 Z" fill="#E9C9A0"/>
    <rect x="314" y="516" width="22" height="26" rx="2" fill="#F4ECDD"/><rect x="314" y="516" width="22" height="5" fill="{a}"/><rect x="318" y="526" width="14" height="2" rx="1" fill="#8A929B"/>
    <circle cx="248" cy="568" r="4.5" fill="#5A3A26"/><circle cx="248" cy="612" r="4.5" fill="#5A3A26"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "vet_scrubs":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; u = c["under"]; us = c["under_shade"]; st = c["steth"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 540 70 480 120 462 L120 640 Z M404 640 C404 540 370 480 320 462 L320 640 Z" fill="{u}"/>
    <path d="M70 640 C74 600 82 570 96 548 M370 640 C366 600 358 570 344 548" stroke="{us}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M60 640 C66 540 100 478 172 450 L220 470 L268 450 C340 478 374 540 380 640 Z" fill="{o}"/>
    <path d="M176 450 L220 530 L264 450 L254 446 L220 508 L186 446 Z" fill="{sh}"/>
    <path d="M186 446 L220 508 L254 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M300 560 L352 560 L350 616 L302 616 Z" fill="{sh}"/><path d="M300 560 L352 560" stroke="{o}" stroke-width="3"/>
    <rect x="312" y="540" width="5" height="26" rx="2" fill="#2B2F3A"/><rect x="322" y="544" width="5" height="22" rx="2" fill="{a}"/>
    <path d="M156 456 C140 500 150 540 178 552" stroke="{st}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M284 456 C300 500 290 540 262 552" stroke="{st}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M178 552 Q200 566 214 586 M262 552 Q240 566 226 586" stroke="{st}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M220 590 L220 606" stroke="{st}" stroke-width="6" stroke-linecap="round"/>
    <circle cx="220" cy="618" r="14" fill="#C9D1D6" stroke="{st}" stroke-width="4"/><circle cx="220" cy="618" r="7" fill="#9AA6AE"/>
    <circle cx="214" cy="588" r="5" fill="#C9D1D6"/><circle cx="226" cy="588" r="5" fill="#C9D1D6"/>
    <path d="M118 540 L118 568" stroke="#5A6A72" stroke-width="2"/><circle cx="118" cy="534" r="9" fill="{a}"/>
    <ellipse cx="118" cy="537" rx="3.5" ry="3" fill="#FFFFFF"/><circle cx="113.5" cy="531.5" r="1.6" fill="#FFFFFF"/><circle cx="116.5" cy="529.5" r="1.6" fill="#FFFFFF"/><circle cx="119.5" cy="529.5" r="1.6" fill="#FFFFFF"/><circle cx="122.5" cy="531.5" r="1.6" fill="#FFFFFF"/>
    <rect x="100" y="566" width="36" height="48" rx="5" fill="#FFFFFF" stroke="#9FB8B4" stroke-width="1.5"/><rect x="100" y="566" width="36" height="12" rx="4" fill="{sh}"/>
    <circle cx="118" cy="590" r="7" fill="{c["skin"]}"/><path d="M111 586 Q118 579 125 586" stroke="{c["hair"]}" stroke-width="4" fill="none"/><rect x="106" y="602" width="24" height="3" rx="1.5" fill="#2B2F3A"/>
    <path d="M150 640 L150 590 M290 640 L290 590" stroke="{sh}" stroke-width="3" opacity="0.6"/>"""
    if c["outfit_style"] == "shawl_cardigan":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; sc = c["shirt"]; ss = c["shirt_shade"]; hc = c["neck_headset"]
        rib = ''.join(f'<path d="M{x} 470 L{x} 640" stroke="{sh}" stroke-width="2" opacity="0.4"/>' for x in list(range(60, 176, 12)) + list(range(268, 390, 12)))
        return f"""
    <defs><clipPath id="sc"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <g clip-path="url(#sc)">{rib}</g>
    <path d="M182 448 L220 500 L258 448 L258 640 L182 640 Z" fill="{sc}"/>
    <path d="M190 446 L220 492 L250 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M186 444 L206 484 L220 474 Z M254 444 L234 484 L220 474 Z" fill="{sc}" stroke="{ss}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M220 480 L220 640" stroke="{ss}" stroke-width="2"/><circle cx="220" cy="530" r="3" fill="{ss}"/><circle cx="220" cy="580" r="3" fill="{ss}"/><circle cx="220" cy="626" r="3" fill="{ss}"/>
    <path d="M166 440 C150 470 160 540 196 640 L176 640 C140 560 128 480 150 446 Z" fill="{sh}"/>
    <path d="M274 440 C290 470 280 540 244 640 L264 640 C300 560 312 480 290 446 Z" fill="{sh}"/>
    <path d="M168 444 C156 476 166 540 200 640" stroke="{o}" stroke-width="4" fill="none" opacity="0.6"/>
    <path d="M272 444 C284 476 274 540 240 640" stroke="{o}" stroke-width="4" fill="none" opacity="0.6"/>
    <circle cx="250" cy="600" r="5" fill="#D8C9A8"/><circle cx="250" cy="628" r="5" fill="#D8C9A8"/>
    <rect x="128" y="534" width="40" height="5" rx="2" fill="{sh}"/><rect x="146" y="514" width="6" height="26" rx="3" fill="#2B2F3A"/><rect x="146" y="512" width="6" height="5" rx="2" fill="#C9A227"/>
    <path d="M150 474 C150 506 176 520 220 520 C264 520 290 506 290 474" stroke="{hc}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <rect x="132" y="456" width="34" height="42" rx="13" fill="{hc}"/><rect x="274" y="456" width="34" height="42" rx="13" fill="{hc}"/>
    <rect x="140" y="464" width="18" height="26" rx="8" fill="{a}"/><rect x="282" y="464" width="18" height="26" rx="8" fill="{a}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "camera_tee":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; st = c["strap"]
        zig = ''.join(f'<path d="M{x} 0 L{x+6} 6 L{x+12} 0" stroke="{a}" stroke-width="2" fill="none"/>' for x in range(0, 168, 12))
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M176 446 Q220 486 264 446" stroke="{sh}" stroke-width="9" fill="none" stroke-linecap="round"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M160 452 C150 500 158 540 176 560" stroke="{st}" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M280 452 C290 500 282 540 264 560" stroke="{st}" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M160 452 C150 500 158 540 176 560 M280 452 C290 500 282 540 264 560" stroke="{a}" stroke-width="2" fill="none" stroke-dasharray="5 5"/>
    <rect x="160" y="548" width="120" height="76" rx="12" fill="#1E2025"/>
    <rect x="160" y="548" width="120" height="16" rx="8" fill="#2E3138"/>
    <rect x="178" y="538" width="30" height="14" rx="3" fill="#2E3138"/><rect x="246" y="540" width="18" height="10" rx="2" fill="#3A3D44"/>
    <rect x="166" y="566" width="20" height="54" rx="6" fill="#3A3D44"/>
    <circle cx="228" cy="590" r="30" fill="#2E3138"/><circle cx="228" cy="590" r="23" fill="#14161A"/><circle cx="228" cy="590" r="15" fill="#2E4A66"/>
    <circle cx="228" cy="590" r="23" fill="none" stroke="#D43A2F" stroke-width="2"/>
    <circle cx="222" cy="584" r="5" fill="#FFFFFF" opacity="0.55"/><circle cx="233" cy="595" r="2" fill="#FFFFFF" opacity="0.4"/>
    <circle cx="266" cy="560" r="4" fill="#D43A2F"/>"""
    if c["outfit_style"] == "fleece_vest":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]; sc = c["shirt"]; ss = c["shirt_shade"]
        quilt = ''.join(f'<path d="M40 {y} Q120 {y-6} 196 {y} M244 {y} Q320 {y-6} 400 {y}" stroke="{sh}" stroke-width="2.5" fill="none" opacity="0.7"/>' for y in range(540, 640, 26))
        return f"""
    <defs><clipPath id="fv"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{sc}"/>
    <g clip-path="url(#fv)">
    <path d="M36 640 L36 560 C40 520 70 492 104 480 L120 640 Z M404 640 L404 560 C400 520 370 492 336 480 L320 640 Z" fill="{ss}"/>
    <path d="M110 470 C140 452 168 446 182 446 L210 520 L210 640 L104 640 C108 600 110 540 110 470 Z" fill="{o}"/>
    <path d="M330 470 C300 452 272 446 258 446 L230 520 L230 640 L336 640 C332 600 330 540 330 470 Z" fill="{o}"/>
    </g>
    <defs><clipPath id="fvp"><path d="M110 470 C140 452 168 446 182 446 L210 520 L210 640 L104 640 C108 600 110 540 110 470 Z M330 470 C300 452 272 446 258 446 L230 520 L230 640 L336 640 C332 600 330 540 330 470 Z"/></clipPath></defs>
    <g clip-path="url(#fvp)">{quilt}</g>
    <path d="M190 446 L220 488 L250 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M186 444 L206 486 L220 470 Z M254 444 L234 486 L220 470 Z" fill="{sc}" stroke="{ss}" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M220 476 L220 640" stroke="{ss}" stroke-width="2"/>
    <circle cx="220" cy="520" r="3" fill="#F4F6F8"/><circle cx="220" cy="560" r="3" fill="#F4F6F8"/><circle cx="220" cy="600" r="3" fill="#F4F6F8"/>
    <path d="M182 446 L210 520 L210 640" stroke="{sh}" stroke-width="5" fill="none"/><path d="M258 446 L230 520 L230 640" stroke="{sh}" stroke-width="5" fill="none"/>
    <path d="M206 520 L206 640" stroke="#C9CED4" stroke-width="2" stroke-dasharray="2 2"/>
    <path d="M178 446 Q172 470 176 486 M262 446 Q268 470 264 486" stroke="{sh}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M196 452 L178 540 M244 452 L262 540" stroke="{a}" stroke-width="4" fill="none"/>
    <rect x="248" y="536" width="42" height="56" rx="5" fill="#FFFFFF" stroke="#8A929B" stroke-width="1.5"/><rect x="248" y="536" width="42" height="12" rx="4" fill="{a}"/>
    <circle cx="269" cy="562" r="8" fill="{c["skin"]}"/><path d="M262 557 Q269 550 276 557" stroke="{c["hair"]}" stroke-width="4" fill="none"/><rect x="256" y="575" width="26" height="3" rx="1.5" fill="#2B2F3A"/><rect x="259" y="582" width="20" height="2.5" rx="1" fill="#8A929B"/>
    <rect x="140" y="498" width="7" height="30" rx="3" fill="#2B2F3A"/><rect x="140" y="496" width="7" height="6" rx="2" fill="#C9A227"/><path d="M128 520 L172 520 L170 528 L130 528 Z" fill="{sh}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{ss}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{ss}" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "wrap_top":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]
        return f"""
    <defs><clipPath id="wt"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M170 446 Q200 446 220 470 Q240 446 270 446 L262 460 L222 540 L178 460 Z" fill="{c["skin_shade"]}"/>
    <g clip-path="url(#wt)">
    <path d="M164 444 L232 546 L360 640 L404 640 L404 600 L280 520 L272 446 Z" fill="{sh}" opacity="0.55"/>
    <path d="M168 446 L224 540 L340 640" stroke="{sh}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M272 446 L234 520" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    </g>
    <path d="M194 452 Q220 492 246 452" stroke="{a}" stroke-width="2.5" fill="none"/><circle cx="220" cy="484" r="7" fill="{a}"/><circle cx="218" cy="482" r="2" fill="#FFFFFF" opacity="0.6"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <rect x="96" y="560" width="62" height="80" rx="6" fill="#B98A5A" transform="rotate(-8 127 600)"/><rect x="102" y="574" width="50" height="66" rx="2" fill="#F7F5EF" transform="rotate(-8 127 600)"/>
    <rect x="114" y="554" width="26" height="12" rx="3" fill="#8C8496" transform="rotate(-8 127 600)"/>
    <g transform="rotate(-8 127 600)"><path d="M108 588 L112 592 L118 584 M108 604 L112 608 L118 600" stroke="#2F7A4A" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <rect x="124" y="587" width="22" height="3" rx="1.5" fill="#8A929B"/><rect x="124" y="603" width="18" height="3" rx="1.5" fill="#8A929B"/><rect x="108" y="618" width="10" height="10" rx="2" fill="none" stroke="#8A929B" stroke-width="2"/><rect x="124" y="621" width="20" height="3" rx="1.5" fill="#8A929B"/></g>"""
    if c["outfit_style"] == "knit_sweater":
        o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]
        knit = ''.join(f'<path d="M{x} 520 Q{x+6} 528 {x} 536 Q{x-6} 544 {x} 552 Q{x+6} 560 {x} 568 Q{x-6} 576 {x} 584 Q{x+6} 592 {x} 600 Q{x-6} 608 {x} 616 Q{x+6} 624 {x} 632" stroke="{sh}" stroke-width="3" fill="none" opacity="0.8"/>' for x in (176, 220, 264))
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    {knit}
    <path d="M150 520 L150 640 M290 520 L290 640" stroke="{sh}" stroke-width="2.5" opacity="0.6" stroke-dasharray="4 4"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M300 470 C332 520 344 580 340 640" stroke="{c["strap"]}" stroke-width="16" fill="none"/><path d="M300 470 C332 520 344 580 340 640" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.18" stroke-dasharray="6 6"/>
    <circle cx="132" cy="540" r="11" fill="{a}"/><circle cx="132" cy="540" r="7" fill="none" stroke="#FFFFFF" stroke-width="2"/><path d="M128 540 L131 543 L137 536" stroke="#FFFFFF" stroke-width="2" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "quarter_zip":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]
        knit = ''.join(f'<path d="M{x} 520 L{x} 640" stroke="{sh}" stroke-width="2" opacity="0.35"/>' for x in range(64, 390, 14))
        return f"""
    <defs><clipPath id="qz"><path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <g clip-path="url(#qz)">{knit}<rect x="0" y="618" width="440" height="22" fill="{sh}"/></g>
    <path d="M190 446 L220 500 L250 446 Z" fill="{c["shirt"]}"/>
    <path d="M190 446 L204 476 L218 470 L208 446 Z M250 446 L236 476 L222 470 L232 446 Z" fill="{c["shirt"]}" stroke="{c["shirt_shade"]}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M172 440 Q220 462 268 440 L272 456 Q246 470 230 470 L220 520 L210 470 Q194 470 168 456 Z" fill="{sh}"/>
    <path d="M220 470 L220 560" stroke="#2B3A44" stroke-width="3"/>
    <rect x="215" y="540" width="10" height="18" rx="3" fill="#C9D3DC"/><circle cx="220" cy="556" r="2" fill="#2B3A44"/>
    <path d="M150 470 Q166 520 178 560" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <rect x="164" y="556" width="34" height="46" rx="5" fill="#F7F9FA" stroke="#C9D3DC" stroke-width="2"/><rect x="168" y="560" width="26" height="12" rx="2" fill="{a}"/>
    <rect x="170" y="578" width="22" height="3" rx="1.5" fill="#7A8A94"/><rect x="170" y="585" width="16" height="3" rx="1.5" fill="#7A8A94"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "chef_jacket":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]
        btn = ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c["cap"]}"/><circle cx="{x-1.5}" cy="{y-1.5}" r="1.5" fill="#FFFFFF" opacity="0.4"/>' for x0 in (196, 258) for y in (520, 560, 600) for x in [x0 + (y - 520) * 0.02])
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{o}"/>
    <path d="M180 456 Q220 488 262 456 L258 478 Q220 504 184 478 Z" fill="{a}"/>
    <path d="M206 486 L196 512 L220 500 L244 512 L234 486 Z" fill="{a}"/><circle cx="220" cy="492" r="7" fill="#A82A24"/>
    <path d="M166 446 Q220 474 274 446 L276 462 Q220 494 164 462 Z" fill="{o}" stroke="{sh}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M164 462 Q200 500 268 520 L276 640" stroke="{sh}" stroke-width="3" fill="none"/>
    {btn}
    <path d="M276 640 L270 520" stroke="{c["cap"]}" stroke-width="2" opacity="0.4"/>
    <rect x="100" y="518" width="44" height="12" rx="3" fill="{sh}" opacity="0.7"/>
    <rect x="108" y="492" width="7" height="32" rx="2" fill="#2B2F36"/><rect x="107" y="490" width="9" height="6" rx="2" fill="{a}"/>
    <path d="M124 494 L124 526 M120 494 L120 504 M128 494 L128 504" stroke="#8A929B" stroke-width="2.5" stroke-linecap="round"/>
    <path d="M118 504 Q124 510 130 504" stroke="#8A929B" stroke-width="2.5" fill="none"/>
    <path d="M310 560 L330 640 L380 640 C380 600 372 570 356 550 Z" fill="#E9E4D8"/><path d="M314 576 L370 566 M320 600 L376 590" stroke="{a}" stroke-width="3" opacity="0.8"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "flannel":
        o = c["outfit"]; sh = c["outfit_shade"]
        plaid = ''.join(f'<path d="M{x} 440 L{x} 640" stroke="{sh}" stroke-width="7" opacity="0.7"/>' for x in range(52, 400, 34))
        plaid += ''.join(f'<path d="M30 {y} L410 {y}" stroke="{sh}" stroke-width="7" opacity="0.7"/>' for y in range(470, 640, 34))
        plaid += ''.join(f'<path d="M{x} 440 L{x} 640" stroke="#1E1A1A" stroke-width="1.6" opacity="0.35"/>' for x in range(69, 400, 34))
        plaid += ''.join(f'<path d="M30 {y} L410 {y}" stroke="#1E1A1A" stroke-width="1.6" opacity="0.35"/>' for y in range(487, 640, 34))
        hp = c.get("headphones", "#2B2F3A")
        return f"""
    <defs><clipPath id="fl"><path d="M36 640 C36 524 88 464 172 446 L194 520 L198 640 Z M404 640 C404 524 352 464 268 446 L246 520 L242 640 Z"/></clipPath></defs>
    <path d="M168 486 C164 430 276 430 272 486" stroke="{hp}" stroke-width="10" fill="none" stroke-linecap="round"/>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["tee"]}"/>
    <path d="M180 448 Q220 488 260 448" stroke="{c["tee_shade"]}" stroke-width="8" fill="none"/>
    <path d="M36 640 C36 524 88 464 172 446 L194 520 L198 640 Z" fill="{o}"/><path d="M404 640 C404 524 352 464 268 446 L246 520 L242 640 Z" fill="{o}"/>
    <g clip-path="url(#fl)">{plaid}</g>
    <path d="M172 446 L152 450 L166 504 L194 520 Z" fill="{sh}"/><path d="M268 446 L288 450 L274 504 L246 520 Z" fill="{sh}"/>
    <circle cx="190" cy="556" r="3.5" fill="#F2E6CF"/><circle cx="192" cy="600" r="3.5" fill="#F2E6CF"/>
    <rect x="104" y="532" width="54" height="48" rx="4" fill="{sh}" opacity="0.6"/><path d="M102 530 L160 530 L156 546 L106 546 Z" fill="{sh}"/>
    <rect x="148" y="474" width="30" height="40" rx="12" fill="{hp}" transform="rotate(-18 163 494)"/><rect x="154" y="480" width="18" height="28" rx="8" fill="{c["accent"]}" transform="rotate(-18 163 494)"/>
    <rect x="262" y="474" width="30" height="40" rx="12" fill="{hp}" transform="rotate(18 277 494)"/><rect x="268" y="480" width="18" height="28" rx="8" fill="{c["accent"]}" transform="rotate(18 277 494)"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "bib_overalls":
        a = c["accent"]; o = c["outfit"]; sh = c["outfit_shade"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 472 L268 446 C352 464 404 524 404 640 Z" fill="{c["tee"]}"/>
    <path d="M176 446 Q220 486 264 446" stroke="{c["tee_shade"]}" stroke-width="8" fill="none"/>
    <path d="M150 640 L150 532 Q150 520 162 520 L278 520 Q290 520 290 532 L290 640 Z" fill="{o}"/>
    <path d="M150 640 L150 532 Q150 520 162 520 L278 520 Q290 520 290 532 L290 640" fill="none" stroke="{a}" stroke-width="2.5" stroke-dasharray="6 5" transform="translate(0 0)"/>
    <path d="M150 536 L120 460 Q116 452 108 456 L96 462 L136 548 Z" fill="{o}"/><path d="M290 536 L320 460 Q324 452 332 456 L344 462 L304 548 Z" fill="{o}"/>
    <rect x="138" y="516" width="26" height="22" rx="4" fill="{a}"/><rect x="144" y="522" width="14" height="10" rx="2" fill="{sh}"/>
    <rect x="276" y="516" width="26" height="22" rx="4" fill="{a}"/><rect x="282" y="522" width="14" height="10" rx="2" fill="{sh}"/>
    <rect x="184" y="548" width="72" height="56" rx="5" fill="{sh}"/><path d="M184 560 L256 560" stroke="{a}" stroke-width="2.5" stroke-dasharray="5 4"/>
    <rect x="196" y="524" width="9" height="34" rx="3" fill="#F2C230"/><rect x="196" y="522" width="9" height="8" rx="3" fill="#2B2F3A"/><circle cx="200.5" cy="540" r="2" fill="#E0453A"/>
    <rect x="212" y="528" width="6" height="30" rx="2" fill="#E9C46A"/><path d="M212 528 L215 520 L218 528 Z" fill="#E8C9A0"/>
    <rect x="226" y="532" width="22" height="26" rx="4" fill="#E0453A"/><rect x="230" y="536" width="14" height="8" rx="2" fill="#2B2F3A"/><circle cx="237" cy="551" r="3.5" fill="#F4F1DE"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["tee_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["tee_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "pharmacy_tunic":
        a = c["accent"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M168 440 Q220 470 272 440 L274 458 Q220 492 166 458 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M166 458 Q220 492 274 458" stroke="{a}" stroke-width="4" fill="none"/>
    <path d="M246 482 L252 640" stroke="{a}" stroke-width="4"/>
    <circle cx="258" cy="512" r="4" fill="{a}"/><circle cx="259" cy="552" r="4" fill="{a}"/><circle cx="260" cy="592" r="4" fill="{a}"/>
    <rect x="104" y="530" width="58" height="52" rx="4" fill="{c["outfit_shade"]}" opacity="0.45"/><path d="M104 530 L162 530" stroke="{a}" stroke-width="3"/>
    <rect x="118" y="506" width="7" height="32" rx="2" fill="#2B2F3A"/><rect x="117" y="504" width="9" height="6" rx="2" fill="{a}"/>
    <rect x="132" y="510" width="6" height="28" rx="2" fill="#E07A5F"/>
    <rect x="286" y="516" width="64" height="40" rx="5" fill="#FFFFFF" stroke="#BFC9CF" stroke-width="2"/><rect x="286" y="516" width="64" height="11" rx="5" fill="{a}"/><rect x="286" y="522" width="64" height="5" fill="{a}"/>
    <path d="M298 534 L304 534 L304 540 L310 540 L310 546 L304 546 L304 552 L298 552 L298 546 L292 546 L292 540 L298 540 Z" fill="#2BA84A"/>
    <rect x="316" y="536" width="28" height="4" rx="2" fill="#3D3552"/><rect x="316" y="545" width="20" height="4" rx="2" fill="#9AA6B2"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "overshirt":
        a = c["accent"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["tee"]}"/>
    <path d="M182 448 Q220 486 258 448" stroke="{c["tee_shade"]}" stroke-width="8" fill="none"/>
    <path d="M36 640 C36 524 88 464 172 446 L196 520 L200 640 Z" fill="{c["outfit"]}"/>
    <path d="M404 640 C404 524 352 464 268 446 L244 520 L240 640 Z" fill="{c["outfit"]}"/>
    <path d="M172 446 L150 448 L162 500 L196 520 Z" fill="{c["outfit_shade"]}"/><path d="M268 446 L290 448 L278 500 L244 520 Z" fill="{c["outfit_shade"]}"/>
    <path d="M200 540 L200 640 M240 540 L240 640" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <circle cx="190" cy="562" r="3.5" fill="#E9E2D6"/><circle cx="191" cy="602" r="3.5" fill="#E9E2D6"/>
    <rect x="104" y="530" width="56" height="56" rx="5" fill="{c["outfit_shade"]}" opacity="0.5"/><path d="M102 528 L162 528 L158 544 L106 544 Z" fill="{c["outfit_shade"]}"/>
    <rect x="280" y="530" width="56" height="56" rx="5" fill="{c["outfit_shade"]}" opacity="0.5"/><path d="M278 528 L338 528 L334 544 L282 544 Z" fill="{c["outfit_shade"]}"/>
    <rect x="292" y="500" width="7" height="36" rx="1.5" fill="{a}" transform="rotate(6 295 518)"/><path d="M292 500 L295.5 490 L299 500 Z" fill="#E8C9A0" transform="rotate(6 295 518)"/><rect x="292" y="532" width="7" height="5" fill="#E07A7A" transform="rotate(6 295 518)"/>
    <path d="M310 498 L322 498 L322 536 L310 536 Z" fill="#F4F4F2" stroke="#9AA0A8" stroke-width="1.5" transform="rotate(-4 316 517)"/>
    <path d="M312 506 L316 506 M312 512 L318 512 M312 518 L316 518 M312 524 L318 524" stroke="#5A606A" stroke-width="1.2" transform="rotate(-4 316 517)"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "field_jacket":
        a = c["accent"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["tee"]}"/>
    <path d="M180 446 Q220 492 260 446" stroke="{c["tee_shade"]}" stroke-width="7" fill="none"/>
    <rect x="212" y="468" width="16" height="48" rx="3" fill="{c["tee_shade"]}"/><circle cx="220" cy="482" r="3" fill="#FFFFFF"/><circle cx="220" cy="502" r="3" fill="#FFFFFF"/>
    <path d="M36 640 C36 524 88 464 172 446 L184 474 L194 640 Z" fill="{c["outfit"]}"/>
    <path d="M404 640 C404 524 352 464 268 446 L256 474 L246 640 Z" fill="{c["outfit"]}"/>
    <path d="M172 442 L146 446 L150 488 L188 480 Z" fill="{c["outfit_shade"]}"/><path d="M268 442 L294 446 L290 488 L252 480 Z" fill="{c["outfit_shade"]}"/>
    <rect x="98" y="528" width="60" height="58" rx="6" fill="{c["outfit_shade"]}" opacity="0.55"/><path d="M96 528 L160 528 L156 546 L100 546 Z" fill="{c["outfit_shade"]}"/><circle cx="128" cy="540" r="3.5" fill="#2B2F22"/>
    <rect x="282" y="528" width="60" height="58" rx="6" fill="{c["outfit_shade"]}" opacity="0.55"/><path d="M280 528 L344 528 L340 546 L284 546 Z" fill="{c["outfit_shade"]}"/><circle cx="312" cy="540" r="3.5" fill="#2B2F22"/>
    <rect x="114" y="512" width="5" height="22" rx="2" fill="#1B2A4A"/><rect x="113" y="510" width="7" height="6" rx="2" fill="{a}"/>
    <path d="M186 452 L206 560 M254 452 L234 560" stroke="{a}" stroke-width="6" stroke-linecap="round"/>
    <rect x="194" y="556" width="52" height="64" rx="5" fill="#FFFFFF" stroke="#C9CED6" stroke-width="2"/><rect x="194" y="556" width="52" height="16" rx="5" fill="{a}"/><rect x="194" y="566" width="52" height="6" fill="{a}"/>
    <text x="220" y="568" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle">PRESS</text>
    <rect x="202" y="580" width="16" height="20" rx="2" fill="#9AA6B2"/><rect x="222" y="582" width="18" height="4" rx="2" fill="#3D3552"/><rect x="222" y="592" width="14" height="4" rx="2" fill="#9AA6B2"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "polo":
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 476 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M206 470 L234 470 L234 548 L206 548 Z" fill="{c["outfit_shade"]}"/>
    <circle cx="220" cy="496" r="4" fill="#FFFFFF"/><circle cx="220" cy="524" r="4" fill="#FFFFFF"/>
    <path d="M172 440 L220 472 L196 500 L160 456 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M268 440 L220 472 L244 500 L280 456 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M276 536 L310 536 Q316 536 316 542 L316 560 Q316 566 310 566 L292 566 L284 574 L285 566 L276 566 Q270 566 270 560 L270 542 Q270 536 276 536 Z" fill="{c["accent"]}"/>
    <circle cx="283" cy="551" r="2.5" fill="{c["outfit_shade"]}"/><circle cx="293" cy="551" r="2.5" fill="{c["outfit_shade"]}"/><circle cx="303" cy="551" r="2.5" fill="{c["outfit_shade"]}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    pony = ''
    if c["hair_style"] == "ponytail":
        pony = f'<path d="M300 226 C352 236 360 300 340 360 C330 392 338 420 350 440 C318 430 304 392 312 350 C320 300 312 262 290 240 Z" fill="{c["hair"]}"/><path d="M318 268 C332 300 330 340 322 372" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>'
    if c["outfit_style"] == "open_blazer":
        g = c["gold"]
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["top"]}"/>
    <path d="M178 444 Q220 512 262 444 L250 440 L220 458 L190 440 Z" fill="{c["skin_shade"]}"/>
    <path d="M184 450 Q220 506 256 450" stroke="#E4D8C0" stroke-width="4" fill="none"/>
    <path d="M192 452 Q220 524 248 452" stroke="{g}" stroke-width="2.5" fill="none"/>
    <circle cx="220" cy="498" r="7.5" fill="none" stroke="{g}" stroke-width="4"/><path d="M220 506 L220 532 M220 520 L228 520 M220 529 L228 529" stroke="{g}" stroke-width="4" stroke-linecap="round"/>
    <path d="M36 640 C36 524 88 464 172 446 L190 520 L204 640 Z" fill="{c["outfit"]}"/>
    <path d="M404 640 C404 524 352 464 268 446 L250 520 L236 640 Z" fill="{c["outfit"]}"/>
    <path d="M172 446 L146 502 L174 512 L162 534 L204 640 L190 520 Z" fill="{c["outfit_shade"]}"/>
    <path d="M268 446 L294 502 L266 512 L278 534 L236 640 L250 520 Z" fill="{c["outfit_shade"]}"/>
    <g transform="translate(-12,22)"><rect x="296" y="548" width="58" height="26" rx="5" fill="#FFFFFF" stroke="#C9CED6" stroke-width="2"/>
    <path d="M304 566 L304 559 L311 553 L318 559 L318 566 Z" fill="{c["accent"]}"/><rect x="324" y="556" width="24" height="4" rx="2" fill="#3D3552"/><rect x="324" y="564" width="16" height="4" rx="2" fill="#9AA6B2"/></g>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "lab_coat":
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M176 444 L220 600 L264 444 Q220 474 176 444 Z" fill="{c["sweater"]}"/>
    <path d="M182 444 Q220 478 258 444" stroke="{c["sweater_shade"]}" stroke-width="7" fill="none"/>
    <path d="M190 446 Q220 470 250 446 L246 440 Q220 460 194 440 Z" fill="#FFFFFF"/>
    <path d="M172 446 L146 516 L188 550 L212 640 L172 640 L122 524 Z" fill="{c["outfit_shade"]}"/>
    <path d="M268 446 L294 516 L252 550 L228 640 L268 640 L318 524 Z" fill="{c["outfit_shade"]}"/>
    <path d="M172 446 L146 516 L188 550 L220 604 L178 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <path d="M268 446 L294 516 L252 550 L220 604 L262 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <rect x="276" y="566" width="50" height="44" rx="4" fill="none" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <rect x="286" y="544" width="7" height="32" rx="2" fill="{c["accent"]}"/><rect x="297" y="548" width="7" height="28" rx="2" fill="#E76F51"/><rect x="308" y="550" width="7" height="26" rx="2" fill="#2B3A42"/>
    <rect x="112" y="556" width="50" height="34" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1.5"/>
    <rect x="112" y="556" width="50" height="9" rx="4" fill="{c["accent"]}"/><rect x="112" y="561" width="50" height="4" fill="{c["accent"]}"/>
    <circle cx="125" cy="577" r="6" fill="#DCE3E8"/><rect x="135" y="572" width="20" height="4" rx="2" fill="#2B3A42"/><rect x="135" y="580" width="14" height="4" rx="2" fill="#9AA6B2"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "blouse_scarf":
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{c["scarf_dot"]}"/>' for x, y in [(190, 452), (206, 462), (234, 462), (250, 452), (212, 488), (226, 500), (218, 520)])
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 470 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    {''.join(f'<path d="M{x} 520 Q{x+6} 580 {x} 640" stroke="{c["outfit_shade"]}" stroke-width="2.5" fill="none" opacity="0.5"/>' for x in (110, 140, 300, 330))}
    <path d="M176 444 Q220 482 264 444 L258 470 Q220 498 182 470 Z" fill="{c["scarf"]}"/>
    <path d="M210 476 L196 540 L214 546 L222 488 Z" fill="{c["scarf"]}"/><path d="M226 480 L242 530 L226 538 L216 488 Z" fill="{c["scarf"]}" opacity="0.92"/>
    <ellipse cx="220" cy="482" rx="12" ry="9" fill="{c["scarf"]}" stroke="#1F5B59" stroke-width="2"/>{dots}
    <path d="M168 452 C164 520 186 566 248 586" stroke="#3D3552" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M272 452 C278 520 268 560 252 586" stroke="#3D3552" stroke-width="5" fill="none" stroke-linecap="round"/>
    <rect x="243" y="582" width="18" height="10" rx="3" fill="#9AA6B2"/>
    <rect x="226" y="590" width="52" height="40" rx="5" fill="#FFFFFF" stroke="#C9CED6" stroke-width="2"/>
    <rect x="226" y="590" width="52" height="10" rx="5" fill="{c["accent"]}"/><rect x="226" y="596" width="52" height="4" fill="{c["accent"]}"/>
    <circle cx="240" cy="614" r="7" fill="#DCD3E4"/><rect x="252" y="609" width="20" height="4" rx="2" fill="#3D3552"/><rect x="252" y="617" width="14" height="4" rx="2" fill="#9AA6B2"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "oxford_tie":
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    {''.join(f'<path d="M{x} 500 L{x} 640" stroke="{c["outfit_shade"]}" stroke-width="2" opacity="0.6"/>' for x in range(96, 350, 18) if abs(x - 220) > 20)}
    <path d="M208 474 L232 474 L228 492 L212 492 Z" fill="{c["tie"]}"/>
    <path d="M212 490 L228 490 L238 600 L220 622 L202 600 Z" fill="{c["tie"]}"/>
    <path d="M206 528 L232 528" stroke="{c["accent"]}" stroke-width="4" stroke-linecap="round"/>
    <path d="M174 440 L220 478 L198 508 L166 452 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M266 440 L220 478 L242 508 L274 452 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3" stroke-linejoin="round"/>
    <path d="M250 500 L250 640" stroke="{c["outfit_shade"]}" stroke-width="3"/><circle cx="256" cy="560" r="3.5" fill="#FFFFFF" stroke="{c["outfit_shade"]}"/><circle cx="256" cy="606" r="3.5" fill="#FFFFFF" stroke="{c["outfit_shade"]}"/>
    <rect x="270" y="536" width="52" height="46" rx="4" fill="none" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <rect x="280" y="512" width="22" height="38" rx="4" fill="#1E2838"/><rect x="283" y="516" width="16" height="22" rx="2" fill="#5D8FD9"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "turtleneck":
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    {''.join(f'<path d="M{x} 470 L{x} 640" stroke="{c["outfit_shade"]}" stroke-width="2.5" opacity="0.55"/>' for x in range(110, 340, 16))}
    <rect x="178" y="420" width="84" height="46" rx="18" fill="{c["outfit_shade"]}"/>
    <path d="M186 436 L254 436 M186 448 L254 448" stroke="{c["outfit"]}" stroke-width="3" opacity="0.6"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <circle cx="160" cy="530" r="13" fill="#FFFFFF"/><path d="M160 520 L166 532 L160 542 L154 532 Z" fill="{c["accent"]}"/><circle cx="160" cy="532" r="2" fill="#FFFFFF"/>"""
    if c["outfit_style"] == "sweater_vest":
        return pony + f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["shirt"]}"/>
    <path d="M176 440 L220 480 L200 506 L168 452 Z" fill="#FFFFFF" stroke="#D8D0C0" stroke-width="2"/><path d="M264 440 L220 480 L240 506 L272 452 Z" fill="#FFFFFF" stroke="#D8D0C0" stroke-width="2"/>
    <path d="M96 640 C100 560 118 500 156 470 L220 560 L284 470 C322 500 340 560 344 640 Z" fill="{c["outfit"]}"/>
    <path d="M156 470 L220 560 L284 470" stroke="{c["outfit_shade"]}" stroke-width="9" fill="none" stroke-linejoin="round"/>
    {''.join(f'<path d="M{x} 580 L{x} 636" stroke="{c["outfit_shade"]}" stroke-width="3" opacity="0.7"/>' for x in range(124, 330, 14) if abs(x - 220) > 10)}
    <path d="M100 630 L340 630" stroke="{c["outfit_shade"]}" stroke-width="8"/>
    <path d="M220 560 L220 640" stroke="{c["outfit_shade"]}" stroke-width="3" opacity="0.6"/>
    <path d="M58 640 C62 590 74 560 92 540" stroke="#D8D0C0" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M382 640 C378 590 366 560 348 540" stroke="#D8D0C0" stroke-width="4" fill="none" stroke-linecap="round"/>
    <rect x="262" y="540" width="44" height="40" rx="4" fill="{c["outfit_shade"]}"/>
    <rect x="270" y="512" width="7" height="36" rx="2" fill="{c["accent"]}"/><path d="M270 512 L273.5 503 L277 512 Z" fill="#3B3F4C"/>
    <rect x="282" y="518" width="6" height="30" rx="2" fill="#3B3F4C"/>"""
    if c["outfit_style"] == "denim_shirt":
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M182 446 Q220 490 258 446 L250 640 L190 640 Z" fill="{c["tee"]}"/>
    <path d="M190 448 Q220 480 250 448" stroke="#D9D3BC" stroke-width="5" fill="none"/>
    <circle cx="220" cy="560" r="22" fill="{c["accent"]}"/><path d="M213 549 L231 560 L213 571 Z" fill="#F4F1DE" stroke="#F4F1DE" stroke-width="2" stroke-linejoin="round"/>
    <path d="M172 446 L150 500 L188 520 L190 640" stroke="{c["outfit_shade"]}" stroke-width="7" fill="none" stroke-linejoin="round"/>
    <path d="M268 446 L290 500 L252 520 L250 640" stroke="{c["outfit_shade"]}" stroke-width="7" fill="none" stroke-linejoin="round"/>
    <path d="M172 446 L150 500 L188 520 L182 448 Z" fill="{c["outfit"]}"/><path d="M268 446 L290 500 L252 520 L258 448 Z" fill="{c["outfit"]}"/>
    <path d="M176 452 L156 498 L186 514" stroke="#E8C66A" stroke-width="2" stroke-dasharray="4 3" fill="none"/><path d="M264 452 L284 498 L254 514" stroke="#E8C66A" stroke-width="2" stroke-dasharray="4 3" fill="none"/>
    <circle cx="186" cy="560" r="4" fill="#E8C66A"/><circle cx="188" cy="604" r="4" fill="#E8C66A"/>
    <rect x="112" y="540" width="56" height="44" rx="4" fill="{c["outfit_shade"]}"/><path d="M112 540 L168 540 L168 556 L140 560 L112 556 Z" fill="{c["outfit"]}" stroke="#E8C66A" stroke-width="1.5" stroke-dasharray="4 3"/>
    <rect x="124" y="522" width="7" height="26" rx="2" fill="#1B1B2F"/><rect x="134" y="526" width="18" height="18" rx="2" fill="#FFE066" transform="rotate(8 143 535)"/>
    <rect x="272" y="540" width="56" height="44" rx="4" fill="{c["outfit_shade"]}"/><path d="M272 540 L328 540 L328 556 L300 560 L272 556 Z" fill="{c["outfit"]}" stroke="#E8C66A" stroke-width="1.5" stroke-dasharray="4 3"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>"""
    if c["outfit_style"] == "nurse_scrubs":
        return f"""
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M182 446 Q220 474 258 446 L254 440 Q220 462 186 440 Z" fill="{c["undershirt"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M36 640 C36 560 52 512 82 488 L96 640 Z" fill="{c["undershirt"]}"/><path d="M404 640 C404 560 388 512 358 488 L344 640 Z" fill="{c["undershirt"]}"/>
    <path d="M82 488 L96 640" stroke="{c["outfit_shade"]}" stroke-width="5"/><path d="M358 488 L344 640" stroke="{c["outfit_shade"]}" stroke-width="5"/>
    <path d="M180 446 L220 520 L260 446 Z" fill="{c["undershirt"]}"/>
    <path d="M180 446 L220 520 L260 446" stroke="{c["outfit_shade"]}" stroke-width="8" fill="none" stroke-linejoin="round"/>
    <path d="M168 452 C150 510 162 556 190 566" stroke="#1B2A4A" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M272 452 C290 500 284 536 272 552" stroke="#1B2A4A" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M190 566 C200 576 214 574 222 564" stroke="#1B2A4A" stroke-width="5" fill="none" stroke-linecap="round"/>
    <circle cx="272" cy="560" r="11" fill="#C9CED6" stroke="#1B2A4A" stroke-width="4"/><circle cx="272" cy="560" r="4.5" fill="#EEF2F5"/>
    <path d="M150 540 L150 586" stroke="{c["accent"]}" stroke-width="3"/><circle cx="150" cy="590" r="6" fill="#1B2A4A"/>
    <rect x="132" y="596" width="36" height="40" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1.5"/><rect x="138" y="602" width="24" height="12" rx="2" fill="#56CCF2"/><rect x="138" y="618" width="20" height="3" rx="1.5" fill="#1B2A4A"/><rect x="138" y="625" width="14" height="3" rx="1.5" fill="#9AA6B2"/>
    <rect x="292" y="560" width="52" height="46" rx="5" fill="{c["outfit_shade"]}"/>
    <rect x="300" y="538" width="7" height="32" rx="2" fill="#1B2A4A"/><rect x="311" y="544" width="9" height="26" rx="2" fill="#C9CED6"/><rect x="311" y="544" width="9" height="5" rx="1" fill="#F4F1DE"/><rect x="324" y="540" width="7" height="30" rx="2" fill="#E76F51"/>"""
    if c["outfit_style"] == "suit":
        return f'''
    <path d="M112 300 C100 360 104 420 120 470 L320 470 C336 420 340 360 328 300 Z" fill="{c["hair"]}"/>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M178 446 L220 610 L262 446 L220 476 Z" fill="{c["blouse"]}"/>
    <path d="M190 446 L220 482 L250 446 L220 466 Z" fill="{c["skin_shade"]}"/>
    <path d="M196 470 Q220 494 244 470" stroke="#F3EBDD" stroke-width="3" fill="none"/>
    <circle cx="202" cy="484" r="3.5" fill="#FFFFFF"/><circle cx="212" cy="492" r="3.5" fill="#FFFFFF"/><circle cx="220" cy="494" r="3.5" fill="#FFFFFF"/><circle cx="228" cy="492" r="3.5" fill="#FFFFFF"/><circle cx="238" cy="484" r="3.5" fill="#FFFFFF"/>
    <path d="M172 446 L144 516 L186 550 L212 640 L172 640 L122 524 Z" fill="{c["outfit_shade"]}"/>
    <path d="M268 446 L296 516 L254 550 L228 640 L268 640 L318 524 Z" fill="{c["outfit_shade"]}"/>
    <path d="M172 446 L144 516 L186 550 L220 610 L178 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <path d="M268 446 L296 516 L254 550 L220 610 L262 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <circle cx="160" cy="512" r="6" fill="{c["accent"]}"/><path d="M156 512 L164 512 M160 508 L160 516" stroke="#7A5E10" stroke-width="1.5"/>
    <circle cx="214" cy="600" r="4" fill="{c["outfit_shade"]}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <rect x="288" y="566" width="44" height="6" rx="3" fill="{c["blouse"]}" opacity="0.8"/>'''
    if c["outfit_style"] == "scrubs":
        return f'''
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M176 446 L220 528 L264 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M176 446 L220 528 L264 446" stroke="{c["outfit_shade"]}" stroke-width="9" fill="none" stroke-linejoin="round"/>
    <path d="M186 430 Q220 462 254 430 L250 448 Q220 474 190 448 Z" fill="{c["mask"]}"/>
    <path d="M192 440 Q220 462 248 440" stroke="#93C4D8" stroke-width="2" fill="none"/>
    <rect x="268" y="530" width="54" height="48" rx="5" fill="{c["outfit_shade"]}"/>
    <rect x="280" y="510" width="7" height="30" rx="2" fill="#1B2A4A"/><rect x="292" y="514" width="7" height="26" rx="2" fill="{c["accent"]}"/>
    <rect x="124" y="532" width="48" height="30" rx="5" fill="#FFFFFF" stroke="{c["outfit_shade"]}" stroke-width="2"/>
    {_tooth(138, 547, 0.32, c["accent"])}<rect x="148" y="540" width="18" height="4" rx="2" fill="#1B2A4A"/><rect x="148" y="549" width="12" height="4" rx="2" fill="#9AA6B2"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'''
    if c["outfit_style"] == "apron":
        stripes = ''.join(f'<path d="M{x} 470 L{x-10} 640" stroke="{c["outfit_shade"]}" stroke-width="5"/>' for x in range(70, 400, 22))
        return f'''
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <clipPath id="tor"><path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z"/></clipPath>
    <g clip-path="url(#tor)" opacity="0.55">{stripes}</g>
    <path d="M172 446 L220 482 L268 446 L258 440 L220 470 L182 440 Z" fill="{c["outfit_shade"]}"/>
    <path d="M168 452 L184 520" stroke="{c["apron_shade"]}" stroke-width="9" stroke-linecap="round"/><path d="M272 452 L256 520" stroke="{c["apron_shade"]}" stroke-width="9" stroke-linecap="round"/>
    <path d="M160 520 L280 520 L300 640 L140 640 Z" fill="{c["apron"]}"/>
    <path d="M160 520 L280 520" stroke="{c["apron_shade"]}" stroke-width="5"/>
    <rect x="182" y="566" width="76" height="46" rx="6" fill="{c["apron_shade"]}"/>
    <rect x="196" y="548" width="7" height="32" rx="2" fill="{c["accent"]}"/><path d="M196 548 L199.5 540 L203 548 Z" fill="#F3E3C8"/>
    <rect x="210" y="552" width="30" height="26" rx="2" fill="#FFF6E8"/><rect x="214" y="558" width="20" height="3" rx="1.5" fill="#9AA6B2"/><rect x="214" y="565" width="14" height="3" rx="1.5" fill="#9AA6B2"/>
    <text x="220" y="598" font-family="Inter" font-weight="800" font-size="12" fill="#F3E3C8" text-anchor="middle" opacity="0.9">EST. 2019</text>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'''
    if c["outfit_style"] == "zip_hoodie":
        return f'''
    <ellipse cx="220" cy="452" rx="122" ry="50" fill="{c["outfit"]}"/><ellipse cx="220" cy="448" rx="94" ry="36" fill="{c["outfit_shade"]}"/>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M184 446 Q220 486 256 446 L248 640 L192 640 Z" fill="{c["tee"]}"/>
    <path d="M192 448 Q220 478 248 448" stroke="#C9D2DB" stroke-width="5" fill="none"/>
    <text x="220" y="566" font-family="Inter" font-weight="800" font-size="20" fill="#2A2F3B" text-anchor="middle">&lt;/&gt;</text>
    <path d="M182 446 L194 640" stroke="{c["outfit_shade"]}" stroke-width="7"/><path d="M258 446 L246 640" stroke="{c["outfit_shade"]}" stroke-width="7"/>
    <path d="M185 452 L196 640" stroke="#AEB8C2" stroke-width="2.5" stroke-dasharray="3 3"/><path d="M255 452 L244 640" stroke="#AEB8C2" stroke-width="2.5" stroke-dasharray="3 3"/>
    <path d="M176 456 L168 534" stroke="{c["accent"]}" stroke-width="4.5" stroke-linecap="round"/><path d="M262 456 L270 534" stroke="{c["accent"]}" stroke-width="4.5" stroke-linecap="round"/>
    <rect x="164" y="532" width="8" height="12" rx="2" fill="#AEB8C2"/><rect x="266" y="532" width="8" height="12" rx="2" fill="#AEB8C2"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M128 640 L142 602 L188 602" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M312 640 L298 602 L252 602" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="290" y="500" width="36" height="36" rx="18" fill="#FFFFFF" opacity="0.92"/><text x="308" y="524" font-family="Inter" font-weight="800" font-size="14" fill="#2A2F3B" text-anchor="middle">{{ }}</text>'''
    if c["outfit_style"] == "coat":
        return f'''
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M178 446 L220 600 L262 446 L220 478 Z" fill="{c["accent"]}"/>
    <path d="M190 446 L220 486 L250 446 L220 470 Z" fill="{c["skin_shade"]}"/>
    <path d="M172 446 L144 520 L184 552 L208 640 L172 640 L122 524 Z" fill="{c["outfit_shade"]}"/>
    <path d="M268 446 L296 520 L256 552 L232 640 L268 640 L318 524 Z" fill="{c["outfit_shade"]}"/>
    <path d="M172 446 L144 520 L184 552 L220 604 L178 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <path d="M268 446 L296 520 L256 552 L220 604 L262 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <path d="M186 452 C170 500 172 540 196 560" stroke="#1B2A4A" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M254 452 C270 500 268 528 254 546" stroke="#1B2A4A" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M196 560 C206 572 222 572 232 562" stroke="#1B2A4A" stroke-width="5" fill="none" stroke-linecap="round"/>
    <circle cx="254" cy="552" r="12" fill="#AEB8C2" stroke="#1B2A4A" stroke-width="4"/><circle cx="254" cy="552" r="5" fill="#E6ECF1"/>
    <rect x="286" y="560" width="50" height="40" rx="5" fill="{c["outfit_shade"]}"/>
    <rect x="296" y="540" width="7" height="30" rx="2" fill="#1B2A4A"/><rect x="308" y="544" width="7" height="26" rx="2" fill="{c["accent"]}"/>
    <rect x="104" y="548" width="56" height="30" rx="4" fill="#FFFFFF" stroke="{c["outfit_shade"]}" stroke-width="2"/>
    <rect x="110" y="556" width="18" height="14" rx="2" fill="{c["accent"]}"/><rect x="132" y="557" width="22" height="4" rx="2" fill="#1B2A4A"/><rect x="132" y="565" width="16" height="4" rx="2" fill="#9AA6B2"/>'''
    if c["outfit_style"] == "cardigan":
        return f'''
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M168 446 L220 640 L272 446 L220 470 Z" fill="{c["accent"]}"/>
    <path d="M184 436 L220 470 L200 492 L170 450 Z" fill="#FFFFFF"/><path d="M256 436 L220 470 L240 492 L270 450 Z" fill="#FFFFFF"/>
    <path d="M168 446 L220 640" stroke="{c["outfit_shade"]}" stroke-width="10"/><path d="M272 446 L220 640" stroke="{c["outfit_shade"]}" stroke-width="10"/>
    <circle cx="190" cy="540" r="5" fill="#F4F1DE"/><circle cx="198" cy="580" r="5" fill="#F4F1DE"/><circle cx="206" cy="620" r="5" fill="#F4F1DE"/>
    <path d="M76 640 C78 580 92 548 112 528" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M364 640 C362 580 348 548 328 528" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <rect x="276" y="548" width="58" height="50" rx="8" fill="{c["outfit_shade"]}"/>
    <rect x="290" y="522" width="8" height="40" rx="2" fill="#F2B63D"/><path d="M290 522 L294 512 L298 522 Z" fill="#E9C9A0"/>
    <rect x="304" y="528" width="7" height="34" rx="2" fill="#56CCF2"/>'''
    if c["outfit_style"] == "blazer":
        return f'''
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M176 446 L220 600 L264 446 L220 474 Z" fill="{c["accent"]}"/>
    <path d="M186 432 L220 476 L196 500 L172 448 Z" fill="#FFFFFF"/><path d="M254 432 L220 476 L244 500 L268 448 Z" fill="#FFFFFF"/>
    <path d="M172 446 L146 512 L190 548 L214 640 L170 640 L120 520 Z" fill="{c["outfit_shade"]}"/>
    <path d="M268 446 L294 512 L250 548 L226 640 L270 640 L320 520 Z" fill="{c["outfit_shade"]}"/>
    <path d="M172 446 L146 512 L190 548 L220 600 L176 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <path d="M268 446 L294 512 L250 548 L220 600 L264 448 Z" fill="{c["outfit"]}" stroke="{c["outfit_shade"]}" stroke-width="3"/>
    <rect x="286" y="560" width="46" height="8" rx="3" fill="{c["accent"]}"/>'''
    return f'''
    <path d="M118 250 C96 330 104 420 128 470 L312 470 C336 420 344 330 322 250 Z" fill="{c["hair"]}"/>
    <ellipse cx="220" cy="452" rx="128" ry="52" fill="{c["outfit_shade"]}"/>
    <rect x="192" y="372" width="56" height="86" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M36 640 C36 524 88 464 172 446 L220 482 L268 446 C352 464 404 524 404 640 Z" fill="{c["outfit"]}"/>
    <path d="M172 446 L220 482 L268 446 L256 440 L220 466 L184 440 Z" fill="{c["outfit_shade"]}"/>
    <path d="M204 478 L200 548" stroke="#FFF6DD" stroke-width="5" stroke-linecap="round"/><path d="M236 478 L240 548" stroke="#FFF6DD" stroke-width="5" stroke-linecap="round"/>
    <circle cx="200" cy="552" r="5" fill="#FFF6DD"/><circle cx="240" cy="552" r="5" fill="#FFF6DD"/>
    <path d="M146 452 C150 520 290 520 294 452" stroke="{c["accent"]}" stroke-width="13" fill="none" stroke-linecap="round"/>
    <rect x="128" y="414" width="34" height="58" rx="14" fill="#1B2A4A"/><rect x="278" y="414" width="34" height="58" rx="14" fill="#1B2A4A"/>
    <rect x="134" y="424" width="22" height="38" rx="9" fill="{c["accent"]}"/><rect x="284" y="424" width="22" height="38" rx="9" fill="{c["accent"]}"/>
    <path d="M70 640 C74 590 86 560 104 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M370 640 C366 590 354 560 336 540" stroke="{c["outfit_shade"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'''

MOUTHS = [
    '<path d="M198 350 Q220 366 242 350" stroke="#8A3B3B" stroke-width="5" fill="none" stroke-linecap="round"/>',
    '<path d="M199 349 Q220 374 241 349 Q220 357 199 349 Z" fill="#6B252B" stroke="#6B252B" stroke-width="2" stroke-linejoin="round"/>',
    '<path d="M198 347 Q220 343 242 347 Q238 381 220 381 Q202 381 198 347 Z" fill="#5E1F24"/><path d="M203 348 Q220 345 237 348 L235 356 Q220 353 205 356 Z" fill="#FFFFFF"/><ellipse cx="220" cy="373" rx="11" ry="6" fill="#E2707A"/>',
    '<path d="M196 346 Q220 341 244 346 Q240 394 220 394 Q200 394 196 346 Z" fill="#5E1F24"/><path d="M202 347 Q220 344 238 347 L236 357 Q220 354 204 357 Z" fill="#FFFFFF"/><ellipse cx="220" cy="384" rx="13" ry="7" fill="#E2707A"/>',
    '<ellipse cx="220" cy="361" rx="12" ry="15" fill="#5E1F24"/><ellipse cx="220" cy="370" rx="7" ry="5" fill="#E2707A"/>',
]

def head(c, mouth, blink):
    if blink:
        eyes = '<path d="M163 294 Q178 305 193 294" stroke="#2E1F18" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M247 294 Q262 305 277 294" stroke="#2E1F18" stroke-width="5" fill="none" stroke-linecap="round"/>'
    else:
        eyes = ''.join(f'<ellipse cx="{x}" cy="292" rx="15" ry="17" fill="#FFFFFF"/><circle cx="{x+1}" cy="294" r="9.5" fill="#2E1F18"/><circle cx="{x+4}" cy="290" r="3.2" fill="#FFFFFF"/>' for x in (178, 262))
    if c["hair_style"] == "side_part_grey_temples":
        hair = _side_part_grey_temples(c)
    elif c["hair_style"] == "twist_high_top":
        hair = _twist_high_top(c)
    elif c["hair_style"] == "welding_cap_plait":
        hair = _welding_cap_plait(c)
    elif c["hair_style"] == "silver_swept_back":
        hair = _silver_swept_back(c)
    elif c["hair_style"] == "silver_streak_layers":
        hair = _silver_streak_layers(c)
    elif c["hair_style"] == "finger_wave_bob":
        hair = _finger_wave_bob(c)
    elif c["hair_style"] == "centre_part_curtain":
        hair = _centre_part_curtain(c)
    elif c["hair_style"] == "salt_pepper_crop":
        hair = _salt_pepper_crop(c)
    elif c["hair_style"] == "bobble_hat_waves":
        hair = _bobble_hat_waves(c)
    elif c["hair_style"] == "curly_crop":
        hair = _curly_crop(c)
    elif c["hair_style"] == "shoulder_flip":
        hair = _shoulder_flip(c)
    elif c["hair_style"] == "top_knot_undercut":
        hair = _top_knot_undercut(c)
    elif c["hair_style"] == "textured_quiff_grey":
        hair = _textured_quiff_grey(c)
    elif c["hair_style"] == "buzz_lineup":
        hair = _buzz_lineup(c)
    elif c["hair_style"] == "braided_top_bun":
        hair = _braided_top_bun(c)
    elif c["hair_style"] == "side_plait":
        hair = _side_plait(c)
    elif c["hair_style"] == "side_part_bun":
        hair = _side_part_bun(c)
    elif c["hair_style"] == "blunt_bangs_waves":
        hair = _blunt_bangs_waves(c)
    elif c["hair_style"] == "curtain_fringe":
        hair = _curtain_fringe(c)
    elif c["hair_style"] == "flat_cap":
        hair = _flat_cap(c)
    elif c["hair_style"] == "curly_puff":
        hair = _curly_puff(c)
    elif c["hair_style"] == "silver_curls":
        hair = _silver_curls(c)
    elif c["hair_style"] == "side_part_waves":
        hair = _side_part_waves(c)
    elif c["hair_style"] == "sandy_swept_grey":
        hair = _sandy_swept_grey(c)
    elif c["hair_style"] == "hijab_wrap":
        hair = _hijab_wrap(c)
    elif c["hair_style"] == "swept_fringe_fade":
        hair = _swept_fringe_fade(c)
    elif c["hair_style"] == "half_up_bun":
        hair = _half_up_bun(c)
    elif c["hair_style"] == "clip_lob":
        hair = _clip_lob(c)
    elif c["hair_style"] == "sun_hat":
        hair = _sun_hat(c)
    elif c["hair_style"] == "curly_fade":
        hair = _curly_fade(c)
    elif c["hair_style"] == "bald_grey_ring":
        h = c["hair"]; hd = c["hair_dark"]
        side = (f'<path d="M124 304 C118 278 120 254 128 236 C136 230 144 230 150 236 C144 256 142 280 144 300 C138 304 130 306 124 304 Z" fill="{h}"/>'
                f'<path d="M130 290 C128 272 130 256 136 244 M140 296 C138 276 140 258 144 246" stroke="{hd}" stroke-width="1.6" fill="none" opacity="0.6" stroke-linecap="round"/>')
        hair = (side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
                f'<path d="M168 200 C194 184 238 182 266 194" stroke="#FFFFFF" stroke-width="8" fill="none" opacity="0.2" stroke-linecap="round"/>'
                f'<path d="M262 206 C270 210 276 216 280 222" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M150 214 C146 220 142 228 140 236 M290 214 C294 220 298 228 300 236" stroke="{c["skin_shade"]}" stroke-width="3" fill="none" opacity="0.35" stroke-linecap="round"/>')
    elif c["hair_style"] == "short_coils":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M122 286 C108 196 156 124 220 122 C284 124 332 196 318 286 C314 258 306 238 294 224 C262 208 178 208 146 224 C134 238 126 258 122 286 Z" fill="{h}"/>')
        import math
        rim = [(220 + 100 * math.cos(math.radians(t)), 214 - 92 * math.sin(math.radians(t))) for t in range(-4, 185, 12)]
        hair += ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{(9, 11.5, 10, 12)[i % 4]}" fill="{h}"/>' for i, (x, y) in enumerate(rim))
        front = [(150 + k * 14, 222 - 14 * math.sin(math.pi * k / 10)) for k in range(11)]
        hair += ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7.5" fill="{h}"/>' for x, y in front)
        coils = [(x, y) for y in range(146, 214, 13) for x in range(150 + (y // 13 % 2) * 7, 292, 14)
                 if ((x - 220) / 96) ** 2 + ((y - 206) / 82) ** 2 < 1]
        hair += ''.join(f'<path d="M{x-4} {y} q4 {(-6, 6)[i % 2]} 8 0" stroke="{hl}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity="0.8" transform="rotate({(i * 37) % 60 - 30} {x} {y})"/>' for i, (x, y) in enumerate(coils) if i % 3 != 1)
        hair += f'<path d="M176 148 C198 136 236 134 262 144" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.12" stroke-linecap="round"/>'
        # pencil tucked behind her right ear (viewer's right)
        hair += ('<g transform="rotate(-22 316 292)"><rect x="317" y="288.5" width="30" height="7" rx="1" fill="#F2C230"/><rect x="317" y="288.5" width="30" height="2.4" fill="#F7D866"/>'
                 '<rect x="345" y="288.5" width="5" height="7" fill="#B9B9B9"/><rect x="349" y="288.5" width="6" height="7" rx="2" fill="#E98B9A"/></g>')
        hair += f'<path d="M316 286 A16 16 0 0 1 316 318 Z" fill="{c["skin_shade"]}"/><path d="M318 292 Q326 300 319 310" stroke="#56331F" stroke-width="2" fill="none" opacity="0.5" stroke-linecap="round"/>'
    elif c["hair_style"] == "curly_bandana":
        h = c["hair"]; hl = c["hair_light"]; a = c["accent"]
        edge = [(150 + k * 14, 222 + 6 * abs(k - 5) ** 0.5) for k in range(11)]
        hair = (f'<path d="M126 292 C108 196 164 140 220 140 C278 140 332 196 314 292 C308 258 300 236 286 222 C254 208 186 208 154 222 C140 236 132 258 126 292 Z" fill="{h}"/>'
                + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{h}"/>' for x, y in edge)
                + ''.join(f'<path d="M{x-5:.0f} {y-2:.0f} q5 7 10 0" stroke="{hl}" stroke-width="2.6" fill="none" stroke-linecap="round"/>' for x, y in edge[::2])
                + f'<path d="M130 268 q-6 -10 2 -18 M310 268 q6 -10 -2 -18 M136 240 q-4 -10 4 -16 M304 240 q4 -10 -4 -16" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                + f'<path d="M138 196 C160 160 190 150 220 150 C250 150 280 160 302 196 L296 210 C274 178 248 168 220 168 C192 168 166 178 144 210 Z" fill="{a}"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#FFFFFF" opacity="0.8"/>' for x, y in ((160, 184), (180, 168), (204, 160), (232, 160), (256, 166), (278, 178), (292, 194), (170, 194), (196, 172), (244, 172), (268, 186)))
                + f'<path d="M296 196 C312 186 322 192 326 202 C316 206 306 204 296 200 Z M298 202 C308 212 310 222 304 230 C298 222 296 212 298 202 Z" fill="{a}"/>')
    elif c["hair_style"] == "wavy_pushback":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M128 272 C122 236 128 206 146 188 L156 198 C144 220 140 246 140 272 Z M312 272 C318 236 312 206 294 188 L284 198 C296 220 300 246 300 272 Z" fill="{h}"/>'
                f'<path d="M134 240 C118 176 150 124 198 112 C216 108 238 108 254 114 C300 126 326 172 306 240 C300 220 286 206 266 202 C248 196 226 194 204 196 C180 198 158 206 146 220 C140 226 136 232 134 240 Z" fill="{h}"/>'
                f'<path d="M152 206 C162 164 190 140 224 132 M170 198 C186 166 214 150 248 148 M200 192 C222 168 254 162 284 176 M240 190 C262 184 286 194 298 214" stroke="{hl}" stroke-width="4.5" fill="none" opacity="0.8" stroke-linecap="round"/>'
                f'<path d="M176 130 C196 118 224 114 246 120" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>')
    elif c["hair_style"] == "sponge_top":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M126 284 C118 244 126 212 144 196 C150 228 140 256 126 284 Z M314 284 C322 244 314 212 296 196 C290 228 300 256 314 284 Z" fill="{h}" opacity="0.55"/>'
                f'<path d="M140 232 C130 190 134 150 158 130 C184 112 256 112 282 130 C306 150 310 190 300 232 C292 216 262 206 220 206 C178 206 148 216 140 232 Z" fill="{h}"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{hl}"/>' for x, y in ((166, 140), (186, 130), (208, 124), (232, 124), (254, 130), (274, 140), (156, 164), (178, 154), (200, 148), (222, 146), (244, 148), (266, 154), (288, 166), (152, 190), (174, 178), (196, 172), (220, 170), (244, 172), (266, 178), (290, 192), (186, 196), (210, 192), (234, 192), (256, 196)))
                + f'<path d="M150 212 C176 204 264 204 290 212" stroke="{h}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "two_braids":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M122 298 C104 184 166 132 220 132 C276 132 336 184 318 298 C312 262 302 238 288 222 C266 210 240 200 220 184 C200 200 174 210 152 222 C138 238 128 262 122 298 Z" fill="{h}"/>'
                f'<path d="M220 136 L220 184" stroke="{c["skin_shade"]}" stroke-width="2.4" stroke-linecap="round"/>'
                f'<path d="M212 146 C188 152 160 176 146 216 M206 166 C184 176 164 196 152 226 M228 146 C252 152 280 176 294 216 M234 166 C256 176 276 196 288 226" stroke="{hl}" stroke-width="4" fill="none" opacity="0.75" stroke-linecap="round"/>'
                f'<path d="M164 160 C184 144 204 138 214 138" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "side_part":
        h = c["hair"]; fade = "#4A362A"
        hair = (f'<path d="M126 270 C116 196 166 152 222 152 C280 152 326 196 314 270 C310 250 304 234 296 222 C266 212 178 212 144 222 C136 236 130 252 126 270 Z" fill="{fade}"/>'
                f'<path d="M136 236 C128 186 160 140 212 132 C266 126 310 150 314 198 C316 214 310 226 302 232 C296 212 278 200 252 196 C226 192 198 196 184 200 C178 190 176 180 178 168 C164 186 148 208 136 236 Z" fill="{h}"/>'
                f'<path d="M178 168 C186 156 198 146 214 140" stroke="{c["skin_shade"]}" stroke-width="2" fill="none" opacity="0.7" stroke-linecap="round"/>'
                f'<path d="M196 184 C220 166 256 162 290 178 M208 196 C234 182 266 182 298 200 M190 152 C220 140 262 142 290 156" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "swept_waves":
        h = c["hair"]; g = c["hair_grey"]
        hair = (f'<path d="M122 284 C104 186 160 136 222 134 C290 134 340 188 318 284 C314 250 304 226 290 212 C262 196 196 196 152 210 C138 228 128 254 122 284 Z" fill="{h}"/>'
                f'<path d="M150 214 C146 168 182 128 228 124 C278 122 312 158 300 212 C290 190 270 178 246 174 C220 172 186 182 150 214 Z" fill="{h}"/>'
                + ''.join(f'<path d="M{x} {y} C{x+8} {y-14} {x+2} {y-26} {x+12} {y-40}" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.14" stroke-linecap="round"/>' for x, y in ((176, 196), (204, 186), (232, 182), (260, 186), (284, 196)))
                + f'<path d="M124 282 C122 258 128 236 140 220 C140 244 136 266 132 290 Z M316 282 C318 258 312 236 300 220 C300 244 304 266 308 290 Z" fill="{g}"/>'
                f'<path d="M196 140 C214 132 240 132 258 138" stroke="{g}" stroke-width="4" fill="none" opacity="0.6" stroke-linecap="round"/>')
    elif c["hair_style"] == "high_ponytail":
        h = c["hair"]
        hair = (f'<path d="M122 290 C104 184 168 136 224 136 C290 136 338 190 318 290 C314 258 306 236 292 222 C262 204 184 204 150 222 C138 240 128 262 122 290 Z" fill="{h}"/>'
                f'<path d="M150 222 C150 186 182 150 226 146 C268 148 294 176 292 222 C262 204 184 204 150 222 Z" fill="{h}"/>'
                f'<path d="M166 214 C178 182 202 160 228 150 M196 208 C206 184 220 166 232 152 M246 206 C244 184 240 166 234 152 M276 214 C268 188 254 166 238 150" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<ellipse cx="234" cy="140" rx="17" ry="8" fill="{c["accent"]}"/><path d="M220 138 Q227 144 234 138 Q241 144 248 138" stroke="#FFFFFF" stroke-width="1.8" fill="none" opacity="0.45"/>')
    elif c["hair_style"] == "salt_pepper_tousle":
        h = c["hair"]; g = c["grey"]
        hair = (f'<path d="M122 284 C108 192 160 148 222 148 C288 148 334 196 318 284 C314 250 304 226 290 212 C260 206 186 206 152 212 C136 228 126 254 122 284 Z" fill="{h}"/>'
                f'<path d="M122 286 C118 258 124 232 140 214 C148 220 150 228 148 236 C138 252 134 270 132 292 Z M318 286 C322 258 316 232 300 214 C292 220 290 228 292 236 C302 252 306 270 308 292 Z" fill="{g}" opacity="0.6"/>'
                f'<path d="M140 220 C126 178 152 140 196 132 L192 120 L214 128 C226 116 248 114 264 122 L262 130 C300 138 322 170 312 216 C302 206 290 204 280 210 C276 196 262 192 252 202 C244 190 228 188 220 202 C208 192 194 194 186 208 C174 198 156 202 140 220 Z" fill="{h}"/>'
                f'<path d="M214 196 C206 210 208 222 218 230 C216 218 220 208 228 200 Z" fill="{h}"/>'
                + ''.join(f'<path d="M{x} {y} q{dx} -5 {dx*2} -9" stroke="{g}" stroke-width="2" fill="none" opacity="0.5" stroke-linecap="round"/>' for x, y, dx in ((162, 196, 2), (184, 172, 2), (232, 158, 2), (270, 176, 1), (292, 196, -1), (204, 150, 2)))
                + f'<path d="M144 214 C146 206 150 200 156 196 M296 196 C302 202 306 208 306 216" stroke="{g}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.5"/>'
                + f'<path d="M130 270 C130 252 134 238 142 226 M310 270 C310 252 306 238 298 226" stroke="{h}" stroke-width="2" fill="none" opacity="0.45" stroke-linecap="round"/>'
                + f'<path d="M176 156 C204 140 246 138 280 152" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "ginger_crop":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M124 272 C110 188 166 146 222 146 C280 146 332 188 316 272 C312 246 304 226 292 212 L282 216 L272 206 L260 213 L248 204 L236 212 L222 203 L208 212 L196 204 L184 213 L172 206 L162 216 L148 214 C136 230 128 250 124 272 Z" fill="{h}"/>'
                f'<path d="M124 272 C122 286 122 296 124 304 L132 302 C130 290 130 280 132 268 Z M316 272 C318 286 318 296 316 304 L308 302 C310 290 310 280 308 268 Z" fill="{h}" opacity="0.85"/>'
                + ''.join(f'<path d="M{x} {y} q{dx} 10 {dx*1.5:.0f} 18" stroke="{hl}" stroke-width="4" fill="none" opacity="0.7" stroke-linecap="round"/>' for x, y, dx in ((176, 166, -3), (200, 158, -2), (226, 156, 0), (252, 160, 2), (276, 170, 3), (190, 184, -2), (240, 180, 1)))
                + f'<path d="M196 156 C214 150 238 150 254 156" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.18" stroke-linecap="round"/>')
    elif c["hair_style"] == "locs_updo":
        h = c["hair"]; hd = c["hair_dark"]; a = c["accent"]
        hair = (f'<ellipse cx="220" cy="122" rx="58" ry="34" fill="{h}"/>'
                + ''.join(f'<path d="M{170+k*14} {98+abs(k-3.5)*4:.0f} Q{176+k*14} 124 {168+k*14} {148-abs(k-3.5)*3:.0f}" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>' for k in range(8))
                + f'<path d="M122 290 C106 186 166 142 222 142 C282 142 336 188 318 290 C314 256 304 232 290 218 C258 206 186 206 150 218 C136 234 126 258 122 290 Z" fill="{h}"/>'
                + ''.join(f'<path d="M{x} {y} Q{(x+220)/2 + (x-220)*0.15:.0f} {(y+150)/2:.0f} {220+(x-220)*0.25:.0f} 150" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.55" stroke-linecap="round"/>' for x, y in ((130, 270), (142, 236), (160, 216), (186, 210), (212, 208), (238, 208), (262, 210), (284, 216), (300, 236), (312, 270)))
                + f'<path d="M168 152 Q220 172 272 152 L270 136 Q220 154 170 136 Z" fill="{a}"/>'
                f'<path d="M176 148 Q220 164 264 148" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.3"/>'
                f'<path d="M190 104 C206 96 236 96 252 104" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.3" stroke-linecap="round"/>')
    elif c["hair_style"] == "shag_bangs":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M116 312 C100 200 160 134 222 134 C286 134 340 200 324 312 C316 290 308 268 298 250 L286 256 L274 247 L260 256 L246 248 L232 257 L218 248 L204 257 L190 248 L176 256 L162 247 L146 254 C136 272 126 292 116 312 Z" fill="{h}"/>'
                f'<path d="M118 284 C110 318 116 346 136 362 L132 340 L144 350 C138 320 140 292 150 262 Z M322 284 C330 318 324 346 304 362 L308 340 L296 350 C302 320 300 292 290 262 Z" fill="{h}"/>'
                f'<path d="M176 150 C154 176 142 214 140 256 M204 140 C190 172 186 210 190 246 M262 144 C282 170 294 206 296 250 M290 168 C304 196 312 230 312 268" stroke="{hl}" stroke-width="6" fill="none" opacity="0.6" stroke-linecap="round"/>'
                f'<path d="M126 296 C122 320 126 340 134 352 M314 296 C318 320 314 340 306 352" stroke="{hl}" stroke-width="5" fill="none" opacity="0.7" stroke-linecap="round"/>'
                f'<path d="M198 152 C214 144 236 144 250 150" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.18" stroke-linecap="round"/>')
    elif c["hair_style"] == "turban":
        tb = c["turban"]; ts = c["turban_shade"]; h = c["hair"]
        hair = (f'<path d="M124 300 C120 282 120 264 124 250 L138 248 C134 266 134 284 136 304 Z M316 300 C320 282 320 264 316 250 L302 248 C306 266 306 284 304 304 Z" fill="{h}"/>'
                f'<path d="M118 254 C108 170 158 104 222 102 C286 104 336 170 322 254 C300 240 262 230 222 232 C182 230 140 240 118 254 Z" fill="{tb}"/>'
                f'<path d="M206 232 L222 212 L238 232 Z" fill="#1E1E24"/>'
                + ''.join(f'<path d="M{124+k*4} {246-k*22} C{160+k*2} {226-k*20} {196} {212-k*20} {222} {214-k*22}" stroke="{ts}" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(4))
                + ''.join(f'<path d="M{316-k*4} {246-k*22} C{280-k*2} {226-k*20} {248} {212-k*20} {222} {214-k*22}" stroke="{ts}" stroke-width="5" fill="none" stroke-linecap="round"/>' for k in range(4))
                + f'<path d="M150 150 C176 124 214 116 236 118" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.16" stroke-linecap="round"/>')
    elif c["hair_style"] == "french_twist":
        h = c["hair"]
        hair = (f'<path d="M124 282 C106 190 166 140 222 142 C280 142 336 192 316 282 C312 250 302 228 290 216 C262 208 236 206 214 210 C188 214 164 222 150 232 C138 246 128 262 124 282 Z" fill="{h}"/>'
                f'<path d="M150 232 C164 196 204 178 250 182 C282 186 304 204 312 232 C292 212 262 204 234 206 C204 208 172 218 150 232 Z" fill="{h}"/>'
                f'<path d="M190 162 C214 150 252 150 284 166 M172 188 C206 168 254 166 296 192 M160 214 C196 192 250 188 300 212" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M150 232 C176 214 214 204 252 206" stroke="#000000" stroke-width="2" fill="none" opacity="0.3" stroke-linecap="round"/>'
                f'<path d="M140 246 C134 262 136 280 142 292" stroke="{h}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "wavy_headband":
        h = c["hair"]; a = c["accent"]
        hair = (f'<path d="M120 300 C104 182 172 140 222 142 C288 140 344 190 320 300 C316 258 306 232 290 216 C270 206 250 210 236 202 C224 214 200 216 182 208 C160 222 134 252 120 300 Z" fill="{h}"/>'
                f'<path d="M236 202 C214 214 188 222 166 240 C178 214 204 200 232 194 Z" fill="{h}"/>'
                f'<path d="M134 250 C140 180 300 180 306 250" stroke="{a}" stroke-width="11" fill="none" stroke-linecap="round"/>'
                f'<path d="M150 222 C176 196 264 196 290 222" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.25" stroke-linecap="round"/>'
                f'<path d="M170 162 C190 150 212 148 220 152 M262 156 C284 162 300 176 306 196" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/>')
    elif c["hair_style"] == "pompadour":
        h = c["hair"]; g = c["grey"]
        hair = (f'<path d="M124 284 C110 196 152 158 198 150 L252 152 C300 156 334 204 316 284 C312 248 302 224 284 212 C242 214 188 216 152 212 C138 232 128 256 124 284 Z" fill="{h}"/>'
                f'<path d="M124 284 C120 262 122 240 132 222 C136 246 134 268 130 290 Z M316 284 C320 262 318 240 308 222 C304 246 306 268 310 290 Z" fill="{g}"/>'
                f'<path d="M150 214 C138 168 168 128 222 122 C272 118 310 140 312 180 C300 168 284 162 266 162 C290 172 302 190 302 208 C276 196 244 196 214 206 C192 214 168 218 150 214 Z" fill="{h}"/>'
                f'<path d="M180 148 C182 168 188 188 198 206" stroke="#000000" stroke-width="2.5" fill="none" opacity="0.35" stroke-linecap="round"/>'
                f'<path d="M196 140 C226 126 268 128 298 150 M206 160 C236 148 272 152 296 172" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.16" stroke-linecap="round"/>'
                f'<path d="M140 226 C142 214 146 206 152 200 M300 200 C306 208 308 216 308 226" stroke="{g}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.8"/>')
    elif c["hair_style"] == "bald":
        h = c["hair"]
        hair = (f'<path d="M126 300 C122 280 124 262 130 250 C136 264 136 284 134 304 Z M314 300 C318 280 316 262 310 250 C304 264 304 284 306 304 Z" fill="{h}" opacity="0.75"/>'
                f'<path d="M176 206 C196 190 232 186 258 196" stroke="#FFFFFF" stroke-width="7" fill="none" opacity="0.18" stroke-linecap="round"/>'
                f'<path d="M248 200 C256 202 262 206 266 210" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.12" stroke-linecap="round"/>')
    elif c["hair_style"] == "pencil_bun":
        h = c["hair"]
        hair = (f'<path d="M124 276 C108 186 168 140 222 140 C278 140 334 186 316 276 C312 246 302 226 288 214 C266 200 244 196 222 196 C200 196 176 200 156 214 C142 226 130 248 124 276 Z" fill="{h}"/>'
                f'<path d="M140 248 C138 200 182 172 232 176 C276 180 304 206 310 246 C292 222 262 208 232 208 C200 208 166 222 140 248 Z" fill="{h}"/>'
                f'<path d="M150 236 C170 206 210 192 248 196" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<path d="M180 160 C198 150 214 148 222 150 M262 156 C284 166 300 184 306 206" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M302 232 C312 250 306 266 314 280" stroke="{h}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "box_braids":
        h = c["hair"]
        hair = (f'<path d="M124 290 C108 186 168 138 222 140 C276 138 336 186 316 290 C312 250 300 226 284 212 C264 196 242 192 222 192 C202 192 176 196 156 212 C140 226 128 250 124 290 Z" fill="{h}"/>'
                + ''.join(f'<path d="M222 {150+i*2} C{222-k} {160+i*4} {222-k*1.6:.0f} {182+i*6} {222-k*2.2:.0f} {196+i*10}" stroke="#3A2A24" stroke-width="1.6" fill="none" opacity="0.35"/>' for i, k in enumerate((14, 30, 46)))
                + ''.join(f'<path d="M222 {150+i*2} C{222+k} {160+i*4} {222+k*1.6:.0f} {182+i*6} {222+k*2.2:.0f} {196+i*10}" stroke="#3A2A24" stroke-width="1.6" fill="none" opacity="0.35"/>' for i, k in enumerate((14, 30, 46)))
                + f'<path d="M222 142 L222 192" stroke="#4A3A32" stroke-width="2.5"/>'
                + f'<path d="M180 160 C196 150 212 148 216 152" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "curtain_lob":
        h = c["hair"]
        hair = (f'<path d="M120 300 C104 190 168 138 222 140 C276 138 340 190 320 300 C316 262 304 236 288 222 C268 206 242 198 222 198 C202 198 176 206 156 222 C140 236 126 262 120 300 Z" fill="{h}"/>'
                f'<path d="M222 194 C190 200 160 222 146 272 L132 274 C136 228 170 196 222 188 Z" fill="{h}"/>'
                f'<path d="M222 194 C254 200 282 222 294 272 L308 274 C304 228 272 196 222 188 Z" fill="{h}"/>'
                f'<path d="M222 146 L222 196" stroke="#000000" stroke-width="2" opacity="0.3"/>'
                f'<path d="M174 164 C194 152 212 150 216 156 M266 160 C288 166 304 184 310 204" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<path d="M210 204 C184 214 164 234 154 262" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "curly_top":
        h = c["hair"]; hd = c["hair_dark"]
        hair = (f'<path d="M126 270 C120 240 124 214 138 198 C142 226 136 250 126 270 Z M314 270 C320 240 316 214 302 198 C298 226 304 250 314 270 Z" fill="{hd}" opacity="0.85"/>'
                f'<path d="M136 226 C128 178 166 150 220 148 C274 150 312 178 304 226 C292 212 266 206 220 206 C174 206 148 212 136 226 Z" fill="{h}"/>')
        import math
        for row, (cy, xs, r) in enumerate([(206, range(150, 300, 17), 13), (190, range(156, 292, 17), 15), (172, range(166, 282, 18), 16), (154, range(180, 266, 19), 16), (140, range(198, 250, 20), 14)]):
            for x in xs:
                yy = cy + abs(x - 220) * 0.18 * (1 if row else 0.4)
                hair += f'<circle cx="{x}" cy="{yy:.0f}" r="{r}" fill="{h}"/>'
                hair += f'<path d="M{x-6} {yy-3:.0f} Q{x} {yy-9:.0f} {x+6} {yy-3:.0f}" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.13" stroke-linecap="round"/>'
    elif c["hair_style"] == "textured_crop":
        h = c["hair"]; hd = c["hair_dark"]
        hair = (f'<path d="M128 266 C122 238 126 214 140 200 C142 224 136 246 128 266 Z M312 266 C318 238 314 214 300 200 C298 224 304 246 312 266 Z" fill="{hd}"/>'
                f'<path d="M134 232 C122 168 166 132 222 130 C278 132 320 168 306 232 C298 216 284 208 268 204 C240 200 200 200 172 204 C156 208 142 216 134 232 Z" fill="{h}"/>'
                f'<path d="M150 214 C156 190 176 174 196 172 C188 186 186 198 192 210 C200 194 210 182 226 176 C222 190 224 202 232 212 C238 196 250 186 266 182 C262 194 266 206 276 214 C282 202 290 196 300 196 C302 206 302 214 298 220 C270 206 180 206 150 214 Z" fill="{h}"/>'
                + ''.join(f'<path d="M{x} {y} C{x+6} {y-14} {x+16} {y-26} {x+30} {y-34}" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.14" stroke-linecap="round"/>' for x, y in [(168, 196), (196, 184), (226, 180), (254, 186)])
                + f'<path d="M170 214 C176 206 184 202 192 204 M214 212 C222 204 230 202 238 206 M258 214 C266 206 274 204 282 208" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>')
    elif c["hair_style"] == "twists":
        h = c["hair"]
        hair = (f'<path d="M126 276 C120 236 128 206 146 192 C150 222 140 250 126 276 Z M314 276 C320 236 312 206 294 192 C290 222 300 250 314 276 Z" fill="{h}"/>'
                f'<path d="M140 226 C132 178 168 150 220 148 C272 150 308 178 300 226 C290 210 262 202 220 202 C178 202 150 210 140 226 Z" fill="{h}"/>')
        for row, (y0, xs) in enumerate([(150, range(160, 286, 14)), (136, range(167, 280, 14)), (124, range(176, 270, 14))]):
            for x in xs:
                hgt = 34 - row * 4
                hair += (f'<rect x="{x-6}" y="{y0 + abs(x-220)//6}" width="12" height="{hgt}" rx="6" fill="{h}"/>'
                         f'<path d="M{x-3} {y0 + abs(x-220)//6 + 6} L{x+3} {y0 + abs(x-220)//6 + 12} M{x-3} {y0 + abs(x-220)//6 + 16} L{x+3} {y0 + abs(x-220)//6 + 22}" stroke="#FFFFFF" stroke-width="1.5" opacity="0.18" stroke-linecap="round"/>')
        hair += f'<path d="M150 214 C164 204 184 198 196 198" stroke="{c["skin"]}" stroke-width="2.5" fill="none" opacity="0.7" stroke-linecap="round"/>'
    elif c["hair_style"] == "trucker_cap":
        cp, cs, ms = c["cap"], c["cap_shade"], c["mesh"]
        hair = (f'<path d="M128 290 C122 262 124 240 132 224 L146 224 C140 246 136 268 128 290 Z M312 290 C318 262 316 240 308 224 L294 224 C300 246 304 268 312 290 Z" fill="{c["hair"]}"/>'
                f'<path d="M130 268 C128 256 128 246 132 236 M310 268 C312 256 312 246 308 236" stroke="{c["grey"]}" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.9"/>'
                f'<path d="M126 232 C118 150 170 108 222 108 C274 108 326 150 314 232 Z" fill="{ms}"/>'
                + ''.join(f'<path d="M{x} 120 L{x} 230" stroke="#C9BFA8" stroke-width="1.2" opacity="0.7"/>' for x in range(134, 312, 7))
                + f'<path d="M150 228 C146 168 176 116 222 112 C268 116 298 168 292 228 Z" fill="{cp}"/>'
                + f'<path d="M222 112 L222 226" stroke="{cs}" stroke-width="2" opacity="0.6"/>'
                + f'<circle cx="222" cy="111" r="5" fill="{cs}"/>'
                + f'<path d="M190 162 L254 162 L254 200 L190 200 Z" fill="{ms}" rx="4"/>'
                + f'<path d="M222 194 L222 170 M222 178 Q212 170 206 174 Q214 182 222 178 M222 172 Q232 164 238 168 Q230 176 222 172 M222 186 Q212 178 206 182 Q214 190 222 186 M222 184 Q232 176 238 180 Q230 188 222 184" stroke="{cp}" stroke-width="2" fill="{cp}" stroke-linejoin="round"/>'
                + f'<path d="M118 238 C150 220 190 214 222 214 C254 214 292 220 322 238 C300 252 262 250 222 248 C182 250 140 252 118 238 Z" fill="{cs}"/>'
                + f'<path d="M124 236 C156 222 192 218 222 218 C252 218 288 222 316 236" stroke="{cp}" stroke-width="3" fill="none" opacity="0.8"/>'
                + f'<path d="M166 132 C194 118 246 118 274 130" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/>')
    elif c["hair_style"] == "faux_hawk":
        hd = c["hair_dark"]
        hair = (f'<path d="M128 262 C122 236 126 212 140 198 C142 222 136 244 128 262 Z M312 262 C318 236 314 212 300 198 C298 222 304 244 312 262 Z" fill="{hd}"/>'
                f'<path d="M136 230 C126 172 168 140 220 138 C272 140 314 172 304 230 C292 210 264 196 220 196 C176 196 148 210 136 230 Z" fill="{hd}"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#E9B994" opacity="0.35"/>' for x in range(146, 300, 11) for y in (188, 200, 212) if abs(x-220) > 40)
                + f'<path d="M178 206 C172 170 186 136 200 118 L208 130 L214 104 L224 122 L232 100 L238 124 L250 112 L252 140 C262 160 266 186 262 206 C246 198 196 198 178 206 Z" fill="{c["hair"]}"/>'
                + ''.join(f'<path d="M{x} 200 C{x+2} 176 {x+6} 152 {x+10} 132" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>' for x in (194, 212, 230, 246))
                + f'<path d="M204 128 C214 120 230 118 240 126" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.25" stroke-linecap="round"/>')
    elif c["hair_style"] == "curly_pony":
        h = c["hair"]
        hair = (f'<path d="M124 286 C110 192 166 148 222 148 C280 148 332 192 316 286 C312 250 302 226 286 212 C252 200 190 200 156 212 C140 226 130 252 124 286 Z" fill="{h}"/>'
                f'<path d="M146 214 C140 176 178 150 222 148 C268 150 302 176 296 214 C272 196 172 196 146 214 Z" fill="{h}"/>'
                + ''.join(f'<path d="M{x} 206 C{x+4} 186 {x+14} 168 {x+30} 158" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.14" stroke-linecap="round"/>' for x in (170, 196, 222, 248))
                + f'<path d="M134 232 C122 246 128 262 120 276 C132 270 136 254 140 240 Z M306 232 C318 246 312 262 320 276 C308 270 304 254 300 240 Z" fill="{h}"/>'
                + f'<path d="M150 208 C144 222 152 230 146 240" stroke="{h}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "silver_swept":
        hd = c["hair_dark"]
        hair = (f'<path d="M124 280 C112 192 160 138 222 136 C286 136 334 188 316 280 C312 246 304 222 290 208 C256 198 188 198 154 208 C138 224 128 250 124 280 Z" fill="{c["hair"]}"/>'
                f'<path d="M138 214 C130 160 172 122 226 120 C282 120 320 156 310 210 C292 190 262 180 226 182 C190 184 160 196 138 214 Z" fill="{c["hair"]}"/>'
                + ''.join(f'<path d="M{x} 204 C{x+6} 176 {x+18} 150 {x+34} 134" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.45" stroke-linecap="round"/>' for x in (158, 182, 206, 230, 254))
                + f'<path d="M150 186 C176 150 236 132 296 158" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.22" stroke-linecap="round"/>'
                + f'<path d="M130 262 C128 244 132 228 140 218 M310 262 C312 244 308 228 300 218" stroke="{hd}" stroke-width="4" fill="none" opacity="0.5" stroke-linecap="round"/>')
    elif c["hair_style"] == "beanie_waves":
        b, bs = c["beanie"], c["beanie_shade"]
        hair = (f'<path d="M128 300 C118 252 128 222 150 206 C152 244 142 272 128 300 Z M312 300 C322 252 312 222 290 206 C288 244 298 272 312 300 Z" fill="{c["hair"]}"/>'
                f'<path d="M150 214 C162 232 196 238 226 228 C200 246 168 248 146 236 Z" fill="{c["hair"]}"/>'
                f'<path d="M126 226 C116 150 170 108 222 108 C276 108 330 150 316 226 C290 212 256 206 220 206 C184 206 150 212 126 226 Z" fill="{b}"/>'
                + ''.join(f'<path d="M{x} {150 if abs(x-220) < 70 else 176} L{x} 214" stroke="{bs}" stroke-width="2.5" opacity="0.6"/>' for x in range(150, 296, 14))
                + f'<path d="M122 230 C150 208 190 202 220 202 C250 202 290 208 318 230 L316 206 C290 188 254 182 220 182 C186 182 150 188 124 206 Z" fill="{bs}"/>'
                + ''.join(f'<path d="M{x} {190 + abs(x-220)//14} L{x} {214 + abs(x-220)//10}" stroke="{b}" stroke-width="3" opacity="0.7"/>' for x in range(134, 310, 10))
                + f'<path d="M166 128 C196 112 246 112 276 126" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.16" stroke-linecap="round"/>')
    elif c["hair_style"] == "crew_grey":
        hair = (f'<path d="M128 262 C122 236 126 212 140 198 C142 222 136 244 128 262 Z M312 262 C318 236 314 212 300 198 C298 222 304 244 312 262 Z" fill="{c["grey"]}"/>'
                f'<path d="M136 230 C126 172 168 140 220 138 C272 140 314 172 304 230 C292 210 264 196 220 196 C176 196 148 210 136 230 Z" fill="{c["hair"]}"/>'
                f'<path d="M142 222 C144 212 148 204 154 198 M298 222 C296 212 292 204 286 198" stroke="{c["grey"]}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"/>'
                f'<path d="M168 160 C198 146 244 146 274 160" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.16" stroke-linecap="round"/>'
                + ''.join(f'<path d="M{x} 198 L{x+3} 186" stroke="{c["hair"]}" stroke-width="3" stroke-linecap="round"/>' for x in range(172, 272, 9)))
    elif c["hair_style"] == "locs_bun":
        hair = (f'<path d="M124 286 C112 196 166 150 222 150 C278 150 330 196 316 286 C310 250 300 226 282 214 C250 204 192 204 158 214 C140 228 130 252 124 286 Z" fill="{c["hair"]}"/>'
                + ''.join(f'<path d="M{x} {y0} Q{x+dx} {y0+30} {x+dx*0.4:.0f} {y0+52}" stroke="#3A2A22" stroke-width="2.5" fill="none" opacity="0.7" stroke-linecap="round"/>' for x, y0, dx in [(150, 196, -8), (172, 176, -6), (196, 164, -4), (244, 164, 4), (268, 176, 6), (290, 196, 8)])
                + f'<path d="M222 152 L222 206" stroke="#3A2A22" stroke-width="2.5" opacity="0.6"/>'
                + f'<path d="M136 230 C128 270 130 300 138 330" stroke="{c["hair"]}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M304 230 C312 270 310 300 302 330" stroke="{c["hair"]}" stroke-width="14" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "hijab":
        outline = "M220 140 C296 140 340 196 338 292 C336 356 342 400 362 458 C320 480 272 488 220 488 C168 488 120 480 78 458 C98 400 104 356 102 292 C100 196 144 140 220 140 Z"
        hair = (f'<path d="{outline} M220 206 C170 206 140 246 140 300 C140 360 176 400 220 400 C264 400 300 360 300 300 C300 246 270 206 220 206 Z" fill="{c["hijab"]}" fill-rule="evenodd"/>'
                f'<path d="M220 206 C170 206 140 246 140 300 C140 360 176 400 220 400 C264 400 300 360 300 300 C300 246 270 206 220 206 Z" fill="none" stroke="{c["hijab_shade"]}" stroke-width="7"/>'
                f'<path d="M160 168 C190 150 250 150 280 168" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M130 380 C150 424 190 442 240 446 M118 414 C150 456 220 468 296 452 M318 360 C320 396 328 424 344 450" stroke="{c["hijab_shade"]}" stroke-width="4" fill="none" opacity="0.8" stroke-linecap="round"/>'
                f'<circle cx="296" cy="388" r="5" fill="{c["accent"]}"/><circle cx="294.5" cy="386.5" r="1.6" fill="#FFFFFF" opacity="0.7"/>')
    elif c["hair_style"] == "swoop":
        hair = (f'<path d="M124 282 C110 188 170 146 222 146 C284 144 334 190 316 282 C312 246 302 222 286 210 C252 202 192 202 156 210 C140 226 128 252 124 282 Z" fill="{c["hair"]}"/>'
                f'<path d="M140 226 C124 168 168 128 226 126 C286 126 324 160 318 212 C306 196 290 188 270 188 C250 190 234 198 214 210 C192 222 164 228 140 226 Z" fill="{c["hair"]}"/>'
                f'<path d="M150 212 C176 180 230 158 300 172" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.18" stroke-linecap="round"/>'
                f'<path d="M168 196 C196 170 244 156 290 160" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.12" stroke-linecap="round"/>')
    elif c["hair_style"] == "skull_cap":
        hair = (f'<path d="M128 252 C120 176 172 136 222 136 C274 136 324 176 314 252 C300 232 270 220 222 220 C174 220 142 232 128 252 Z" fill="{c["cap"]}"/>'
                f'<path d="M128 252 C142 232 174 220 222 220 C270 220 300 232 314 252 L312 238 C298 216 268 206 222 206 C176 206 144 216 130 238 Z" fill="{c["cap_shade"]}"/>'
                f'<path d="M168 162 C196 146 244 144 276 158" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M134 256 C132 272 132 286 136 296 M306 256 C308 272 308 286 304 296" stroke="{c["hair"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "side_braid":
        import math
        hair = (f'<path d="M124 284 C106 184 172 144 222 144 C288 142 338 190 318 286 C314 248 302 224 286 210 C254 196 190 196 156 210 C140 226 128 254 124 284 Z" fill="{c["hair"]}"/>'
                f'<path d="M220 148 C206 168 196 188 192 204" stroke="#000000" stroke-width="2" opacity="0.3" fill="none"/>'
                f'<path d="M170 172 C186 160 204 154 214 154 M232 156 C262 156 290 172 302 196" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.16" stroke-linecap="round"/>')
        if c.get("safety_glasses"):
            hair += ('<path d="M150 196 Q220 160 290 196 L284 214 Q252 198 220 198 Q188 198 156 214 Z" fill="#CFE8F5" opacity="0.75" stroke="#2B2F3A" stroke-width="3" stroke-linejoin="round"/>'
                     '<path d="M150 198 Q140 206 132 222 M290 198 Q300 206 308 222" stroke="#2B2F3A" stroke-width="4" fill="none" stroke-linecap="round"/>'
                     '<path d="M174 196 Q196 186 214 186" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.8" stroke-linecap="round"/>')
    elif c["hair_style"] == "flat_fade":
        hair = (f'<path d="M126 276 C120 236 128 206 146 192 C150 222 140 250 126 276 Z M314 276 C320 236 312 206 294 192 C290 222 300 250 314 276 Z" fill="{c["hair"]}" opacity="0.5"/>'
                f'<path d="M140 228 C132 176 170 150 220 148 C270 150 308 176 300 228 C290 210 262 200 220 200 C178 200 150 210 140 228 Z" fill="{c["hair"]}"/>'
                f'<path d="M178 202 C190 196 204 194 214 194" stroke="{c["skin"]}" stroke-width="2.5" fill="none" opacity="0.8" stroke-linecap="round"/>'
                f'<path d="M172 166 C200 156 240 156 268 166" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "asym_bob":
        hair = (f'<path d="M116 340 C94 196 168 142 222 144 C292 140 354 194 334 380 L306 386 C316 304 308 246 292 222 L152 214 C138 242 132 292 140 340 Z" fill="{c["hair"]}"/>'
                f'<path d="M146 228 C148 172 196 140 250 146 C298 152 324 190 316 252 C304 222 282 206 250 204 C214 206 182 216 146 228 Z" fill="{c["hair"]}"/>'
                f'<path d="M168 168 C194 150 236 144 270 154 M262 166 C290 176 306 200 312 230" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.16" stroke-linecap="round"/>'
                f'<path d="M322 280 C326 310 324 340 318 370" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.12" stroke-linecap="round"/>')
    elif c["hair_style"] == "tousled":
        hair = (f'<path d="M122 282 C106 172 182 146 222 150 C298 144 338 204 318 284 C312 244 300 216 272 204 C232 216 180 216 150 208 C134 228 126 254 122 282 Z" fill="{c["hair"]}"/>'
                f'<path d="M136 216 C120 166 160 128 206 126 L196 112 L226 124 C240 112 262 110 280 118 L272 128 C306 138 324 170 312 214 C300 202 290 198 280 206 C274 190 260 184 248 198 C240 182 224 180 214 196 C204 182 188 184 180 200 C170 188 152 192 136 216 Z" fill="{c["hair"]}"/>'
                f'<path d="M208 194 C200 212 204 228 216 236 C212 222 214 208 222 198 Z" fill="{c["hair"]}"/>'
                f'<path d="M172 158 C196 140 240 134 280 150 M190 178 C214 160 252 158 290 172" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "space_buns":
        hair = (f'<path d="M122 286 C104 178 172 142 222 142 C290 140 342 190 318 288 C314 248 302 222 284 208 C250 198 198 198 160 206 C140 224 126 254 122 286 Z" fill="{c["hair"]}"/>'
                f'<path d="M222 146 L222 196" stroke="#000000" stroke-width="2" opacity="0.35"/>'
                f'<path d="M168 166 C186 154 208 150 216 154 M230 154 C254 150 280 160 296 178" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/>')
    elif c["hair_style"] == "long_curly":
        hair = (f'<path d="M122 292 C102 176 176 138 224 140 C294 138 346 190 318 292 C316 250 306 224 288 208 C258 212 216 206 192 190 C176 214 150 232 136 246 C128 260 124 276 122 292 Z" fill="{c["hair"]}"/>'
                f'<path d="M190 150 C196 170 196 182 192 192" stroke="#000000" stroke-width="2" opacity="0.25" fill="none"/>'
                f'<path d="M214 152 C250 146 288 162 302 190 M150 196 C158 180 170 166 184 158" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.2" stroke-linecap="round"/>')
    elif c["hair_style"] == "receding":
        hair = (f'<path d="M124 282 C112 226 126 196 150 182 C152 210 150 236 144 262 C136 268 128 274 124 282 Z" fill="{c["hair"]}"/>'
                f'<path d="M316 282 C328 226 314 196 290 182 C288 210 290 236 296 262 C304 268 312 274 316 282 Z" fill="{c["hair"]}"/>'
                f'<path d="M150 182 C176 164 200 170 206 176 C190 176 168 182 152 196 Z" fill="{c["hair"]}"/><path d="M290 182 C264 164 240 170 234 176 C250 176 272 182 288 196 Z" fill="{c["hair"]}"/>'
                f'<path d="M136 230 C134 250 134 266 138 280 M304 230 C306 250 306 266 302 280" stroke="#8E8A86" stroke-width="2" fill="none" opacity="0.6" stroke-linecap="round"/>')
    elif c["hair_style"] == "pixie":
        hair = (f'<path d="M124 278 C110 184 170 146 222 146 C284 144 334 190 318 278 C314 244 304 222 290 210 C262 214 236 206 220 196 C196 214 166 222 148 216 C136 232 128 254 124 278 Z" fill="{c["hair"]}"/>'
                f'<path d="M150 218 C140 170 178 138 228 138 C280 138 312 170 306 214 C290 196 266 190 244 194 C226 206 188 222 150 218 Z" fill="{c["hair"]}"/>'
                f'<path d="M168 196 C190 168 236 156 276 166 M196 208 C220 186 252 180 288 188" stroke="#8E8A86" stroke-width="3" fill="none" opacity="0.55" stroke-linecap="round"/>'
                f'<path d="M180 158 C206 146 244 146 270 156" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.35" stroke-linecap="round"/>')
    elif c["hair_style"] == "afro":
        hair = (f'<path d="M128 262 C124 200 168 168 222 168 C276 168 318 200 314 262 C304 226 286 206 262 200 C236 210 204 210 178 200 C154 208 136 230 128 262 Z" fill="{c["hair"]}"/>'
                f'<path d="M150 188 C180 166 260 164 292 188" stroke="{c["accent"]}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "ponytail":
        hair = (f'<path d="M122 286 C104 178 174 142 222 142 C290 140 342 190 318 288 C314 246 300 218 280 204 C252 190 196 190 164 204 C140 222 126 252 122 286 Z" fill="{c["hair"]}"/>'
                f'<path d="M170 196 C196 182 250 180 278 194" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<path d="M180 160 C204 148 244 148 268 158" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<rect x="296" y="214" width="20" height="14" rx="6" fill="{c["accent"]}" transform="rotate(30 306 221)"/>')
    elif c["hair_style"] == "fringe":
        hair = (f'<path d="M122 284 C104 180 168 142 222 144 C290 140 340 196 318 286 C314 250 304 228 290 214 L130 214 C126 236 122 260 122 284 Z" fill="{c["hair"]}"/>'
                f'<path d="M132 222 C128 170 172 136 226 136 C286 134 320 172 312 222 C300 212 290 214 280 222 C272 210 258 210 248 224 C238 210 222 212 212 226 C202 212 186 212 176 226 C166 212 150 212 132 222 Z" fill="{c["hair"]}"/>'
                f'<path d="M170 160 C200 146 250 144 282 158" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "curly":
        import math
        hair = f'<path d="M122 286 C104 176 184 140 222 144 C300 140 340 204 318 288 C312 246 298 222 272 210 C232 222 180 222 150 214 C134 234 126 260 122 286 Z" fill="{c["hair"]}"/>'
        for i in range(13):
            a = math.pi * (1.05 - 1.1 * i / 12)
            x, y = 220 + 104 * math.cos(a), 250 - 100 * math.sin(a)
            hair += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{27 if 2 < i < 10 else 22}" fill="{c["hair"]}"/>'
    elif c["hair_style"] == "waves":
        hair = (f'<path d="M108 420 C80 360 96 300 104 250 C112 176 170 140 222 142 C286 140 344 186 338 260 C346 310 362 360 330 420 C316 380 318 340 316 300 C314 250 300 224 282 212 C250 232 194 230 160 206 C138 236 126 270 126 310 C124 350 126 386 108 420 Z" fill="{c["hair"]}"/>'
                f'<path d="M130 196 C170 160 270 156 312 196" stroke="{c["accent"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                f'<path d="M114 330 Q104 360 116 392 M326 330 Q338 360 326 392" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>')
    elif c["hair_style"] == "half_up":
        h = c["hair"]
        hair = (f'<path d="M122 300 C104 180 172 140 222 142 C290 140 344 192 318 300 C314 256 302 228 282 212 C262 222 240 222 226 210 C212 222 190 226 172 216 C150 232 128 262 122 300 Z" fill="{h}"/>'
                f'<path d="M226 150 C214 178 190 206 150 232 C164 196 190 166 226 150 Z" fill="{h}"/>'
                f'<path d="M226 150 C250 166 280 186 300 230 C290 210 262 196 236 192 Z" fill="{h}"/>'
                f'<path d="M168 172 C188 156 212 152 220 158" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.17" stroke-linecap="round"/>'
                f'<path d="M262 160 C286 166 304 184 310 206" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.13" stroke-linecap="round"/>'
                f'<path d="M212 172 C196 194 176 212 158 226" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "long_straight":
        hair = (f'<path d="M124 290 C104 176 176 140 222 142 C292 140 344 190 318 290 C314 248 300 222 276 206 C262 220 236 226 222 214 C206 228 176 226 158 212 C138 232 128 260 124 290 Z" fill="{c["hair"]}"/>'
                f'<path d="M222 150 L222 212" stroke="#000000" stroke-width="2" opacity="0.35"/>'
                f'<path d="M170 168 C190 154 214 152 218 160" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.18" stroke-linecap="round"/>'
                f'<path d="M262 160 C286 164 304 182 310 204" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.14" stroke-linecap="round"/>')
    elif c["hair_style"] == "side_part":
        hair = (f'<path d="M122 284 C104 172 178 140 226 144 C300 140 342 206 318 286 C314 246 302 220 282 206 C252 210 214 208 190 200 C170 214 150 224 140 238 C130 252 124 268 122 284 Z" fill="{c["hair"]}"/>'
                f'<path d="M176 150 C222 128 296 146 312 204 C282 186 236 186 196 208 C184 190 178 172 176 150 Z" fill="{c["hair"]}"/>'
                f'<path d="M178 154 C182 176 188 192 196 206" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.25" stroke-linecap="round"/>'
                f'<path d="M214 150 C250 144 286 160 300 186" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/>')
    elif c["hair_style"] == "bob":
        hair = f'<path d="M112 330 C92 190 168 140 222 144 C290 140 352 190 330 330 L304 336 C314 280 304 236 286 216 C252 236 196 234 160 210 C140 240 130 280 138 336 Z" fill="{c["hair"]}"/>'
    elif c["hair_style"] == "quiff":
        hair = (f'<path d="M124 280 C110 196 150 160 196 152 L250 154 C300 156 336 206 316 282 C312 246 302 222 282 210 C240 214 186 216 150 210 C136 230 128 254 124 280 Z" fill="{c["hair"]}"/>'
                f'<path d="M146 212 C130 158 170 112 232 108 C284 104 318 128 314 168 C302 152 282 146 262 150 C288 162 304 184 302 204 C272 192 238 198 210 210 C188 218 164 220 146 212 Z" fill="{c["hair"]}"/>'
                f'<path d="M178 150 C204 128 246 120 290 130" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.18"/>')
    elif c["hair_style"] == "buzz":
        hair = (f'<path d="M126 268 C114 186 176 150 222 150 C276 148 330 188 316 268 C310 236 300 214 284 202 C250 212 192 212 158 202 C140 216 130 240 126 268 Z" fill="{c["hair"]}"/>'
                f'<path d="M126 268 C114 186 176 150 222 150 C276 148 330 188 316 268" stroke="{c["hair"]}" stroke-width="3" fill="none" opacity="0.6"/>'
                f'<path d="M134 244 C130 270 128 290 132 304 M308 244 C312 270 312 290 308 304" stroke="{c["hair"]}" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.85"/>'
                f'<path d="M176 168 C204 156 246 156 272 166" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.12" stroke-linecap="round"/>')
    elif c["hair_style"] == "man_bun":
        hair = (f'<path d="M124 282 C110 186 170 144 222 144 C284 142 334 188 316 282 C312 246 302 222 286 208 C252 198 192 198 156 208 C140 224 128 252 124 282 Z" fill="{c["hair"]}"/>'
                f'<path d="M154 210 C148 170 184 142 226 140 C272 140 300 166 296 204 C266 190 212 190 154 210 Z" fill="{c["hair"]}"/>'
                f'<path d="M170 196 C192 168 236 158 278 168 M184 182 C206 160 246 156 284 176 M196 206 C214 186 250 180 288 192" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.16" stroke-linecap="round"/>')
    elif c["hair_style"] == "slick_back":
        hair = (f'<path d="M122 280 C108 184 168 140 222 140 C286 138 336 186 318 282 C314 246 304 222 288 208 C252 196 192 196 156 208 C140 224 128 250 122 280 Z" fill="{c["hair"]}"/>'
                f'<path d="M156 208 C150 172 182 138 226 136 C276 134 304 160 300 200 C270 186 214 186 156 208 Z" fill="{c["hair"]}"/>'
                f'<path d="M172 190 C196 160 248 152 286 166 M180 204 C206 178 250 172 292 184" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.16" stroke-linecap="round"/>')
    elif c["hair_style"] == "undercut":
        h = c["hair"]; hd = c["hair_dark"]
        hair = (f'<path d="M126 286 C120 248 124 220 138 202 C144 230 136 260 126 286 Z M314 286 C320 248 316 220 302 202 C296 230 304 260 314 286 Z" fill="{hd}" opacity="0.55"/>'
                f'<path d="M136 226 C126 168 168 130 226 128 C284 128 322 166 306 224 C300 206 286 196 268 194 C236 196 196 206 168 210 C154 212 142 218 136 226 Z" fill="{h}"/>'
                f'<path d="M150 214 C170 176 214 160 262 166 C238 172 216 186 204 206 Z" fill="{h}"/>'
                f'<path d="M176 168 C200 150 236 144 266 150 M200 186 C220 170 246 164 272 168" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M290 196 C298 200 304 208 306 220" stroke="{hd}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif c["hair_style"] == "low_chignon":
        h = c["hair"]
        hair = (f'<path d="M122 292 C104 182 170 136 224 138 C292 138 340 196 318 292 C314 262 306 240 294 226 C262 212 214 206 178 214 C156 222 136 248 122 292 Z" fill="{h}"/>'
                f'<path d="M184 146 C164 168 150 200 146 240 C182 206 246 196 300 224 C290 182 250 150 184 146 Z" fill="{h}"/>'
                f'<path d="M186 146 C178 164 172 182 170 200" stroke="#000000" stroke-width="2.5" fill="none" opacity="0.3" stroke-linecap="round"/>'
                f'<path d="M196 160 C232 156 270 170 292 200 M168 196 C204 180 252 182 290 210" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.16" stroke-linecap="round"/>'
                f'<path d="M132 250 C128 266 128 282 130 296" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.12" stroke-linecap="round"/>')
    elif c["hair_style"] == "short":
        hair = f'<path d="M122 282 C106 172 182 146 222 150 C298 144 338 204 318 284 C312 244 300 216 272 204 C232 216 180 216 150 208 C134 228 126 254 122 282 Z" fill="{c["hair"]}"/>'
    elif c["hair_style"] == "long_side_sweep":
        h = c["hair"]; hl = c["hair_light"]
        hair = (f'<path d="M122 300 C104 180 172 140 222 142 C290 140 344 192 318 300 C314 256 304 230 288 214 C258 206 222 206 196 200 C176 214 150 228 138 248 C130 264 124 282 122 300 Z" fill="{h}"/>'
                f'<path d="M184 150 C230 128 300 150 314 214 C290 196 256 190 224 198 C206 204 190 218 174 236 C176 210 178 176 184 150 Z" fill="{h}"/>'
                f'<path d="M186 156 C184 178 182 200 178 224" stroke="{c["skin_shade"]}" stroke-width="2" fill="none" opacity="0.5" stroke-linecap="round"/>'
                f'<path d="M204 168 C236 154 276 160 300 190 M200 184 C228 172 262 176 290 198" stroke="{hl}" stroke-width="4" fill="none" opacity="0.8" stroke-linecap="round"/>'
                f'<path d="M150 186 C162 166 176 156 184 152" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>')
    else:
        hair = f'<circle cx="220" cy="146" r="38" fill="{c["hair"]}"/><path d="M119 286 C104 176 188 150 228 160 C300 148 344 210 321 292 C312 250 292 226 262 216 C230 242 172 246 140 236 C128 250 122 268 119 286 Z" fill="{c["hair"]}"/>'
    glasses = '<rect x="149" y="272" width="58" height="42" rx="10" fill="none" stroke="#1B2A4A" stroke-width="5"/><rect x="233" y="272" width="58" height="42" rx="10" fill="none" stroke="#1B2A4A" stroke-width="5"/><path d="M207 289 Q220 282 233 289" stroke="#1B2A4A" stroke-width="4.5" fill="none"/><path d="M149 284 L128 280 M291 284 L312 280" stroke="#1B2A4A" stroke-width="4.5" stroke-linecap="round"/>' if c["glasses"] == "square" else '<rect x="152" y="278" width="52" height="34" rx="12" fill="none" stroke="#7A5E10" stroke-width="3"/><rect x="236" y="278" width="52" height="34" rx="12" fill="none" stroke="#7A5E10" stroke-width="3"/><path d="M204 292 Q220 286 236 292" stroke="#7A5E10" stroke-width="3" fill="none"/><path d="M152 290 L128 284 M288 290 L312 284" stroke="#7A5E10" stroke-width="3" stroke-linecap="round"/>' if c["glasses"] == "thin" else '<circle cx="178" cy="293" r="27" fill="none" stroke="#1B2A4A" stroke-width="4.5"/><circle cx="262" cy="293" r="27" fill="none" stroke="#1B2A4A" stroke-width="4.5"/><path d="M205 290 Q220 283 235 290" stroke="#1B2A4A" stroke-width="4.5" fill="none"/>' if c["glasses"] else ''
    if c["glasses"] == "clear_frame":
        glasses = ('<rect x="148" y="272" width="60" height="44" rx="14" fill="#E8D8C8" fill-opacity="0.22" stroke="#C9B8A6" stroke-width="5"/><rect x="232" y="272" width="60" height="44" rx="14" fill="#E8D8C8" fill-opacity="0.22" stroke="#C9B8A6" stroke-width="5"/>'
                   '<path d="M208 288 Q220 281 232 288" stroke="#C9B8A6" stroke-width="4.5" fill="none"/><path d="M148 284 L128 280 M292 284 L312 280" stroke="#C9B8A6" stroke-width="4.5" stroke-linecap="round"/>'
                   '<path d="M156 280 L166 276 M240 280 L250 276" stroke="#FFFFFF" stroke-width="3" opacity="0.5" stroke-linecap="round"/>')
    if c["glasses"] == "wire_round":
        glasses = ('<circle cx="178" cy="293" r="25" fill="#FFFFFF" fill-opacity="0.06" stroke="#B8923A" stroke-width="2.5"/><circle cx="262" cy="293" r="25" fill="#FFFFFF" fill-opacity="0.06" stroke="#B8923A" stroke-width="2.5"/>'
                   '<path d="M203 289 Q220 281 237 289" stroke="#B8923A" stroke-width="2.5" fill="none"/><path d="M153 288 L128 282 M287 288 L312 282" stroke="#B8923A" stroke-width="2.5" stroke-linecap="round"/>')
    if c["glasses"] == "tortoise":
        glasses = ('<rect x="148" y="274" width="60" height="38" rx="7" fill="#FFFFFF" fill-opacity="0.08" stroke="#6B3E22" stroke-width="5.5"/><rect x="232" y="274" width="60" height="38" rx="7" fill="#FFFFFF" fill-opacity="0.08" stroke="#6B3E22" stroke-width="5.5"/>'
                   '<path d="M152 280 L162 276 M238 280 L250 276" stroke="#C08A4A" stroke-width="2.5" stroke-linecap="round"/>'
                   '<path d="M208 288 Q220 281 232 288" stroke="#6B3E22" stroke-width="4.5" fill="none"/><path d="M148 284 L128 280 M292 284 L312 280" stroke="#6B3E22" stroke-width="4.5" stroke-linecap="round"/>')
    if c["glasses"] == "rect_gold":
        glasses = ('<rect x="150" y="274" width="56" height="38" rx="8" fill="none" stroke="#C9963A" stroke-width="3"/><rect x="234" y="274" width="56" height="38" rx="8" fill="none" stroke="#C9963A" stroke-width="3"/>'
                   '<path d="M206 286 Q220 279 234 286" stroke="#C9963A" stroke-width="3" fill="none"/><path d="M150 284 L128 279 M290 284 L312 279" stroke="#C9963A" stroke-width="3" stroke-linecap="round"/>')
    if c["glasses"] == "round_thick":
        glasses = '<circle cx="178" cy="292" r="27" fill="none" stroke="#141418" stroke-width="6"/><circle cx="262" cy="292" r="27" fill="none" stroke="#141418" stroke-width="6"/><path d="M205 288 Q220 280 235 288" stroke="#141418" stroke-width="5" fill="none"/><path d="M151 286 L128 280 M289 286 L312 280" stroke="#141418" stroke-width="5" stroke-linecap="round"/>'
    if c["glasses"] == "half_rim":
        glasses = ('<path d="M150 296 Q152 312 178 312 Q204 312 206 296" fill="none" stroke="#8A939C" stroke-width="1.8"/><path d="M234 296 Q236 312 262 312 Q288 312 290 296" fill="none" stroke="#8A939C" stroke-width="1.8"/>'
                   '<path d="M148 296 L148 282 Q150 276 160 276 L206 278 L206 296 M292 296 L292 282 Q290 276 280 276 L234 278 L234 296" stroke="#1E2228" stroke-width="5.5" fill="none" stroke-linejoin="round"/>'
                   '<path d="M206 284 Q220 278 234 284" stroke="#1E2228" stroke-width="3.5" fill="none"/><path d="M148 282 L128 278 M292 282 L312 278" stroke="#1E2228" stroke-width="4" stroke-linecap="round"/>'
                   '<path d="M158 286 L168 282 M242 286 L252 282" stroke="#FFFFFF" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>')
    if c["glasses"] == "browline":
        glasses = ('<rect x="150" y="276" width="56" height="36" rx="12" fill="none" stroke="#B8A27A" stroke-width="2.5"/><rect x="234" y="276" width="56" height="36" rx="12" fill="none" stroke="#B8A27A" stroke-width="2.5"/>'
                   '<path d="M150 284 Q152 274 176 274 L206 276 L206 286 M290 284 Q288 274 264 274 L234 276 L234 286" stroke="#1E1A1A" stroke-width="7" fill="none" stroke-linejoin="round"/>'
                   '<path d="M206 282 Q220 276 234 282" stroke="#B8A27A" stroke-width="3" fill="none"/><path d="M150 282 L128 278 M290 282 L312 278" stroke="#1E1A1A" stroke-width="4.5" stroke-linecap="round"/>')
    if c["glasses"] == "oval_chain":
        glasses = ('<ellipse cx="178" cy="294" rx="29" ry="22" fill="#FFFFFF" fill-opacity="0.06" stroke="#B8323A" stroke-width="4.5"/><ellipse cx="262" cy="294" rx="29" ry="22" fill="#FFFFFF" fill-opacity="0.06" stroke="#B8323A" stroke-width="4.5"/>'
                   '<path d="M207 290 Q220 283 233 290" stroke="#B8323A" stroke-width="4" fill="none"/><path d="M149 290 L128 284 M291 290 L312 284" stroke="#B8323A" stroke-width="4" stroke-linecap="round"/>'
                   '<path d="M158 284 L168 279 M242 284 L252 279" stroke="#FFFFFF" stroke-width="3" opacity="0.45" stroke-linecap="round"/>'
                   '<path d="M129 286 C118 330 124 378 150 418 M311 286 C322 330 316 378 290 418" stroke="#E0B85A" stroke-width="3.5" fill="none" stroke-dasharray="0.1 6" stroke-linecap="round"/>')
    if c["glasses"] == "cat_eye":
        glasses = '<path d="M148 284 Q150 274 166 274 L196 276 Q206 278 204 292 Q200 312 178 312 Q154 312 150 296 Z" fill="none" stroke="#5A2E4A" stroke-width="4.5" stroke-linejoin="round"/><path d="M292 284 Q290 274 274 274 L244 276 Q234 278 236 292 Q240 312 262 312 Q286 312 290 296 Z" fill="none" stroke="#5A2E4A" stroke-width="4.5" stroke-linejoin="round"/><path d="M204 288 Q220 281 236 288" stroke="#5A2E4A" stroke-width="4" fill="none"/><path d="M148 282 L130 276 M292 282 L310 276" stroke="#5A2E4A" stroke-width="4" stroke-linecap="round"/><path d="M146 282 L140 272 M294 282 L300 272" stroke="#5A2E4A" stroke-width="5" stroke-linecap="round"/>'
    if c["glasses"] == "thin_black":
        glasses = ('<rect x="150" y="275" width="56" height="36" rx="9" fill="#FFFFFF" fill-opacity="0.06" stroke="#1C1C22" stroke-width="3"/><rect x="234" y="275" width="56" height="36" rx="9" fill="#FFFFFF" fill-opacity="0.06" stroke="#1C1C22" stroke-width="3"/>'
                   '<path d="M206 288 Q220 281 234 288" stroke="#1C1C22" stroke-width="3" fill="none"/><path d="M150 286 L126 280 M290 286 L314 280" stroke="#1C1C22" stroke-width="3" stroke-linecap="round"/>'
                   '<path d="M160 282 L168 278 M244 282 L252 278" stroke="#FFFFFF" stroke-width="2.2" opacity="0.4" stroke-linecap="round"/>')
    if c["glasses"] == "geo_terracotta":
        lens = lambda x: f'<path d="M{x-28} 284 L{x-18} 272 L{x+18} 272 L{x+28} 284 L{x+24} 304 L{x+12} 313 L{x-12} 313 L{x-24} 304 Z" fill="#FFFFFF" fill-opacity="0.07" stroke="#B4532F" stroke-width="4.5" stroke-linejoin="round"/>'
        glasses = (lens(178) + lens(262) + '<path d="M206 286 Q220 279 234 286" stroke="#B4532F" stroke-width="4" fill="none"/>'
                   '<path d="M150 284 L127 279 M290 284 L313 279" stroke="#B4532F" stroke-width="4" stroke-linecap="round"/>'
                   '<path d="M164 280 L172 276 M248 280 L256 276" stroke="#FFFFFF" stroke-width="2.4" opacity="0.45" stroke-linecap="round"/>')
    if c["glasses"] == "tortoise_round":
        glasses = ('<circle cx="178" cy="293" r="25" fill="#FFFFFF" fill-opacity="0.07" stroke="#5E3620" stroke-width="5"/><circle cx="262" cy="293" r="25" fill="#FFFFFF" fill-opacity="0.07" stroke="#5E3620" stroke-width="5"/>'
                   '<circle cx="178" cy="293" r="25" fill="none" stroke="#B4783A" stroke-width="2.4" stroke-dasharray="5 9" opacity="0.85"/><circle cx="262" cy="293" r="25" fill="none" stroke="#B4783A" stroke-width="2.4" stroke-dasharray="5 9" opacity="0.85"/>'
                   '<path d="M203 289 Q220 281 237 289" stroke="#5E3620" stroke-width="4" fill="none"/><path d="M153 288 L128 282 M287 288 L312 282" stroke="#5E3620" stroke-width="4" stroke-linecap="round"/>'
                   '<path d="M162 280 L170 275 M246 280 L254 275" stroke="#FFFFFF" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>')
    if c.get("headset"):
        hc = c["headset"]
        glasses += (f'<path d="M112 300 C104 196 160 128 220 126 C280 128 336 196 328 300" stroke="{hc}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                    f'<rect x="104" y="280" width="30" height="48" rx="12" fill="{hc}"/><rect x="306" y="280" width="30" height="48" rx="12" fill="{hc}"/>'
                    f'<rect x="110" y="290" width="10" height="28" rx="5" fill="{c["accent"]}"/><rect x="320" y="290" width="10" height="28" rx="5" fill="{c["accent"]}"/>'
                    f'<path d="M124 322 C130 360 150 376 182 380" stroke="{hc}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                    f'<rect x="178" y="372" width="18" height="12" rx="6" fill="{hc}"/>')
    beard = ''
    if c.get("stubble"):
        beard = f'<path d="M132 318 C140 380 178 410 220 412 C262 410 300 380 308 318 C298 352 280 368 258 366 Q220 356 182 366 C160 368 142 352 132 318 Z" fill="{c["hair"]}" opacity="0.35"/><path d="M198 337 Q220 330 242 337 Q232 341 220 339 Q208 341 198 337 Z" fill="{c["hair"]}" opacity="0.55"/>'
    if c.get("beard"):
        beard = f'<path d="M126 300 C128 372 170 414 220 416 C270 414 312 372 314 300 C304 340 286 356 264 352 Q220 338 176 352 C154 356 136 340 126 300 Z" fill="{c["hair"]}"/><path d="M190 340 Q205 330 220 336 Q235 330 250 340 Q236 346 220 342 Q204 346 190 340 Z" fill="{c["hair"]}"/>'
    if c.get("beard_grey"):
        beard += ''.join(f'<path d="M{x} {y} q{dx} 8 {dx*2} 14" stroke="#B9B4AE" stroke-width="2.2" fill="none" opacity="0.7" stroke-linecap="round"/>' for x, y, dx in [(150, 360, 2), (166, 378, 2), (184, 392, 1), (204, 398, 0), (236, 398, 0), (256, 392, -1), (274, 378, -2), (290, 360, -2)])
    if c.get("mustache"):
        beard += f'<path d="M188 340 Q202 324 220 332 Q238 324 252 340 Q238 346 220 340 Q202 346 188 340 Z" fill="{c["hair"]}"/>'
    if c.get("goatee"):
        beard += f'<path d="M204 386 Q220 394 236 386 L234 394 Q228 400 220 400 Q212 400 206 394 Z" fill="{c["hair"]}"/>'
    blush = '0.5' if c["glasses"] else '0.25'
    if c.get("freckles"):
        beard += ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#B9774E" opacity="0.6"/>' for x, y in [(146, 318), (156, 326), (168, 320), (160, 312), (274, 320), (284, 312), (292, 326), (280, 328), (208, 312), (232, 312)])
    back = ''
    if c["hair_style"] == "french_twist":
        h = c["hair"]; cl = c["clip"]
        back = (f'<path d="M262 138 C306 140 330 172 328 214 C326 248 314 270 300 282 L286 260 C298 240 304 214 298 188 C292 166 280 152 262 146 Z" fill="{h}"/>'
                f'<path d="M270 150 C292 160 308 184 310 210 M276 166 C292 178 300 196 300 222 M300 150 C318 170 324 196 318 236" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M286 146 C300 160 306 180 304 204" stroke="#000000" stroke-width="2.5" fill="none" opacity="0.3" stroke-linecap="round"/>'
                f'<g transform="rotate(24 314 156)"><rect x="294" y="146" width="40" height="16" rx="7" fill="{cl}"/>'
                + ''.join(f'<rect x="{x}" y="158" width="4.5" height="14" rx="2" fill="{cl}"/>' for x in (298, 305, 312, 319, 326))
                + f'<circle cx="303" cy="152" r="2.5" fill="#C48A4E" opacity="0.8"/><circle cx="316" cy="156" r="2" fill="#3A2412" opacity="0.6"/><circle cx="326" cy="151" r="2.4" fill="#C48A4E" opacity="0.7"/></g>')
    if c["hair_style"] == "pencil_bun":
        h = c["hair"]
        back = (f'<g transform="rotate(-32 262 120)"><rect x="196" y="116" width="132" height="9" rx="2" fill="#F2C14E"/><rect x="196" y="116" width="132" height="3" fill="#FFFFFF" opacity="0.35"/>'
                f'<rect x="318" y="116" width="10" height="9" fill="#B8BEC6"/><rect x="326" y="116" width="10" height="9" rx="3" fill="#F29BA0"/>'
                f'<path d="M196 116 L182 120.5 L196 125 Z" fill="#E9C9A0"/><path d="M186 119 L182 120.5 L186 122 Z" fill="#2B2F3A"/></g>'
                f'<ellipse cx="258" cy="128" rx="44" ry="38" fill="{h}"/>'
                f'<path d="M226 118 Q258 92 290 118 M232 140 Q258 118 286 142" stroke="#000000" stroke-width="3" fill="none" opacity="0.18" stroke-linecap="round"/>'
                f'<path d="M234 108 Q252 96 270 100" stroke="#FFFFFF" stroke-width="3.5" fill="none" opacity="0.16" stroke-linecap="round"/>'
                f'<path d="M296 112 Q312 104 308 90 M222 122 Q208 114 214 100" stroke="{h}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if c["hair_style"] == "box_braids":
        h = c["hair"]
        back = ''.join(f'<path d="M{x} 210 C{x+d} 290 {x+d} 380 {x+d*1.3:.0f} {y}" stroke="{h}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                       f'<path d="M{x} 216 C{x+d} 290 {x+d} 380 {x+d*1.3:.0f} {y-6}" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.13" stroke-dasharray="6 6"/>'
                       for x, d, y in [(150, -40, 470), (162, -34, 488), (176, -28, 476), (290, 40, 470), (278, 34, 488), (264, 28, 476), (138, -44, 452), (302, 44, 452)])
        back += ''.join(f'<rect x="{x}" y="{y}" width="13" height="7" rx="2" fill="{c["accent"]}"/>' for x, y in [(102, 452), (346, 452), (118, 470), (330, 470)])
    if c["hair_style"] == "curtain_lob":
        h = c["hair"]
        back = (f'<path d="M124 226 C96 292 98 370 106 414 Q136 430 168 412 C174 376 170 330 160 290 Z" fill="{h}"/>'
                f'<path d="M316 226 C344 292 342 370 334 414 Q304 430 272 412 C266 376 270 330 280 290 Z" fill="{h}"/>'
                f'<path d="M112 300 Q104 350 114 398 M328 300 Q336 350 326 398" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.13" stroke-linecap="round"/>')
    if c["hair_style"] == "curly_pony":
        import math
        h = c["hair"]
        pts = [(236 + 40 * math.cos(math.radians(t)), 98 - 34 * math.sin(math.radians(t))) for t in range(0, 360, 40)]
        back = (f'<ellipse cx="236" cy="96" rx="48" ry="40" fill="{h}"/>' + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="{h}"/>' for x, y in pts)
                + ''.join(f'<path d="M{x-8:.0f} {y-4:.0f} Q{x:.0f} {y+6:.0f} {x+8:.0f} {y-4:.0f}" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.16" stroke-linecap="round"/>' for x, y in pts[:6])
                + f'<ellipse cx="230" cy="140" rx="30" ry="10" fill="{c["accent"]}"/><path d="M206 138 Q218 146 230 138 Q242 146 254 138" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.4"/>')
    if c["hair_style"] == "curly_bandana":
        import math
        h = c["hair"]; hl = c["hair_light"]
        pts = [(220 + 124 * math.cos(math.radians(t)), 258 - 132 * math.sin(math.radians(t))) for t in range(-60, 241, 20)]
        pts = [(x, y) for x, y in pts if y < 400 and not (176 < x < 264 and y > 360)]
        back = (f'<path d="M100 380 C70 300 80 170 150 130 C190 108 250 108 290 130 C360 170 370 300 340 380 C320 400 290 400 268 380 L172 380 C150 400 120 400 100 380 Z" fill="{h}"/>'
                + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="24" fill="{h}"/>' for x, y in pts)
                + ''.join(f'<path d="M{x-8:.0f} {y-4:.0f} Q{x:.0f} {y+6:.0f} {x+8:.0f} {y-4:.0f}" stroke="{hl}" stroke-width="2.8" fill="none" opacity="0.7" stroke-linecap="round"/>' for x, y in pts))
    if c["hair_style"] == "beanie_waves":
        h = c["hair"]
        back = (f'<path d="M124 220 C96 260 104 300 92 340 C80 380 100 410 92 440 C120 452 150 440 162 420 C150 380 140 330 146 280 Z" fill="{h}"/>'
                f'<path d="M316 220 C344 260 336 300 348 340 C360 380 340 410 348 440 C320 452 290 440 278 420 C290 380 300 330 294 280 Z" fill="{h}"/>'
                f'<path d="M110 300 Q100 340 110 380 Q118 410 104 432 M330 300 Q340 340 330 380 Q322 410 336 432" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M124 330 Q112 370 126 410 M316 330 Q328 370 314 410" stroke="#000000" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>')
    if c["hair_style"] == "locs_bun":
        back = (f'<ellipse cx="222" cy="128" rx="46" ry="36" fill="{c["hair"]}"/>'
                + ''.join(f'<path d="M{x} 100 Q{x+4} 128 {x} 156" stroke="#3A2A22" stroke-width="2.5" fill="none" opacity="0.7"/>' for x in (194, 210, 226, 242))
                + f'<rect x="196" y="150" width="52" height="10" rx="5" fill="{c["accent"]}"/>'
                + ''.join(f'<path d="M{x} 230 C{x+d} 300 {x+d} 360 {x+d*0.6:.0f} {y}" stroke="{c["hair"]}" stroke-width="19" fill="none" stroke-linecap="round"/><path d="M{x} 236 C{x+d} 300 {x+d} 360 {x+d*0.6:.0f} {y-6}" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.12" stroke-dasharray="7 6"/>' for x, d, y in [(126, -6, 400), (136, -16, 424), (146, -24, 440), (314, 6, 400), (304, 16, 424), (294, 24, 440)]))
    if c["hair_style"] == "side_braid":
        bx = [326, 334, 338, 338, 334, 328, 322]
        back = f'<path d="M290 220 C326 250 336 290 330 320" stroke="{c["hair"]}" stroke-width="26" fill="none" stroke-linecap="round"/>'
        back += ''.join(f'<ellipse cx="{bx[i]}" cy="{310 + i*24}" rx="{17 - i*0.9:.1f}" ry="15" fill="{c["hair"]}" transform="rotate({-18 if i % 2 else 18} {bx[i]} {310 + i*24})"/>' for i in range(7))
        back += ''.join(f'<path d="M{bx[i]-12} {304 + i*24} Q{bx[i]} {314 + i*24} {bx[i]+12} {302 + i*24}" stroke="#FFFFFF" stroke-width="2.5" fill="none" opacity="0.15"/>' for i in range(7))
        back += f'<rect x="312" y="460" width="20" height="9" rx="4" fill="{c["accent"]}"/><path d="M314 468 Q322 492 330 468 Z" fill="{c["hair"]}"/>'
    if c["hair_style"] == "man_bun":
        back = (f'<ellipse cx="226" cy="124" rx="40" ry="32" fill="{c["hair"]}"/><path d="M200 112 Q226 96 252 112" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<rect x="208" y="146" width="36" height="9" rx="4" fill="{c["accent"]}"/>')
    if c["hair_style"] == "afro":
        import math
        back = f'<ellipse cx="220" cy="218" rx="136" ry="114" fill="{c["hair"]}"/>' + ''.join(f'<circle cx="{220+130*math.cos(math.radians(a)):.0f}" cy="{218-110*math.sin(math.radians(a)):.0f}" r="22" fill="{c["hair"]}"/>' for a in range(-20, 201, 20))
    if c["hair_style"] == "space_buns":
        back = ''.join(f'<circle cx="{x}" cy="150" r="40" fill="{c["hair"]}"/><path d="M{x-24} 136 Q{x} 118 {x+24} 136" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.15" stroke-linecap="round"/><path d="M{x-30} 176 Q{x} 190 {x+30} 176" stroke="{c["accent"]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in (150, 290))
    if c["hair_style"] == "long_curly":
        pts = [(118, 232, 24), (110, 272, 24), (106, 314, 24), (108, 356, 24), (118, 394, 23), (322, 232, 24), (330, 272, 24), (334, 314, 24), (332, 356, 24), (322, 394, 23), (146, 194, 28), (294, 194, 28), (220, 178, 56)]
        back = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c["hair"]}"/>' for x, y, r in pts) + f'<path d="M112 220 L328 220 L330 380 Q300 404 270 392 L170 392 Q140 404 110 380 Z" fill="{c["hair"]}"/>' + ''.join(f'<path d="M{x-12} {y-6} Q{x} {y+10} {x+12} {y-4}" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.16" stroke-linecap="round"/>' for x, y, r in pts[:10])
    if c["hair_style"] == "half_up":
        h = c["hair"]
        back = (f'<path d="M126 230 C108 300 112 380 104 446 Q132 458 160 446 C152 380 146 300 150 240 Z" fill="{h}"/>'
                f'<path d="M314 230 C332 300 328 380 336 446 Q308 458 280 446 C288 380 294 300 290 240 Z" fill="{h}"/>'
                f'<path d="M116 300 Q110 360 116 420 M324 300 Q330 360 324 420" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.13" stroke-linecap="round"/>'
                f'<ellipse cx="222" cy="122" rx="34" ry="28" fill="{h}"/><path d="M200 112 Q222 98 244 112" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.16" stroke-linecap="round"/>'
                f'<rect x="200" y="140" width="44" height="10" rx="5" fill="{c["outfit"]}"/>')
    if c["hair_style"] == "wavy_headband":
        h = c["hair"]
        side = (f'<path d="M130 220 C104 260 118 296 106 332 C96 364 114 390 104 424 Q130 440 160 428 C150 392 158 344 150 300 C146 270 146 246 150 232 Z" fill="{h}"/>'
                f'<path d="M116 300 Q106 326 114 352 M112 376 Q106 396 114 414" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>')
        back = side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
    if c["hair_style"] == "shag_bangs":
        h = c["hair"]; hl = c["hair_light"]
        side = (f'<path d="M126 220 C102 280 96 350 100 420 L116 408 L122 434 L140 414 L152 428 L158 408 C160 360 158 310 150 262 Z" fill="{h}"/>'
                f'<path d="M112 310 C106 350 108 386 114 410 M132 330 C128 366 132 396 140 414" stroke="{hl}" stroke-width="6" fill="none" opacity="0.75" stroke-linecap="round"/>')
        back = side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
    if c["hair_style"] == "locs_updo":
        h = c["hair"]; hd = c["hair_dark"]
        side = ''.join(f'<path d="M{x} {y0} C{x-6} {y0+60} {x-4} {y0+120} {x+2} {y1}" stroke="{h}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                       f'<path d="M{x} {y0} C{x-6} {y0+60} {x-4} {y0+120} {x+2} {y1}" stroke="{hd}" stroke-width="2" fill="none" stroke-dasharray="3 5" opacity="0.6"/>' for x, y0, y1 in ((128, 240, 404), (140, 250, 420), (116, 252, 380)))
        back = side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
    if c["hair_style"] == "high_ponytail":
        h = c["hair"]
        back = (f'<path d="M236 132 C270 108 318 118 334 158 C350 200 346 250 340 300 C336 344 344 380 334 420 C324 392 314 364 316 326 C318 280 322 236 306 196 C294 166 268 150 244 150 Z" fill="{h}"/>'
                f'<path d="M290 134 C318 150 330 190 330 236 M318 300 C318 340 324 370 332 400" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.15" stroke-linecap="round"/>'
                f'<path d="M300 170 C314 210 316 260 312 300" stroke="#000000" stroke-width="2.5" fill="none" opacity="0.2" stroke-linecap="round"/>')
    if c["hair_style"] == "long_side_sweep":
        h = c["hair"]; hl = c["hair_light"]
        back = (f'<path d="M126 226 C100 296 104 380 112 450 Q140 466 166 448 C160 380 156 310 156 250 Z" fill="{h}"/>'
                f'<path d="M314 220 C348 290 350 380 346 470 C344 500 330 520 312 528 C300 500 292 470 290 440 C288 380 288 310 284 250 Z" fill="{h}"/>'
                f'<path d="M118 300 Q110 360 120 430 M330 290 C340 350 342 410 334 480 M312 300 C320 360 318 430 310 500" stroke="{hl}" stroke-width="4" fill="none" opacity="0.7" stroke-linecap="round"/>')
    if c["hair_style"] == "two_braids":
        h = c["hair"]; hl = c["hair_light"]
        side = f'<path d="M128 232 C120 270 126 300 136 330" stroke="{h}" stroke-width="28" fill="none" stroke-linecap="round"/>'
        for i in range(8):
            x = 138 + i * 2.4; y = 334 + i * 22
            side += f'<ellipse cx="{x:.1f}" cy="{y}" rx="{15 - i*0.7:.1f}" ry="13" fill="{h}" transform="rotate({-20 if i % 2 else 20} {x:.1f} {y})"/>'
            side += f'<path d="M{x-9:.1f} {y-5} Q{x:.1f} {y+4} {x+9:.1f} {y-6}" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.8" stroke-linecap="round"/>'
        side += f'<rect x="146" y="500" width="18" height="8" rx="4" fill="{c["accent"]}"/><path d="M148 507 Q155 530 162 507 Z" fill="{h}"/>'
        back = side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
    if c["hair_style"] == "sun_hat":
        back = _sun_hat_back(c)
    if c["hair_style"] == "clip_lob":
        back = _clip_lob_back(c)
    if c["hair_style"] == "shoulder_flip":
        back = _shoulder_flip_back(c)
    if c["hair_style"] == "half_up_bun":
        back = _half_up_bun_back(c)
    if c["hair_style"] == "curly_puff":
        back = _curly_puff_back(c)
    if c["hair_style"] == "blunt_bangs_waves":
        back = _blunt_bangs_waves_back(c)
    if c["hair_style"] == "side_part_bun":
        back = _side_part_bun_back(c)
    if c["hair_style"] == "braided_top_bun":
        back = _braided_top_bun_back(c)
    if c["hair_style"] == "bobble_hat_waves":
        back = _bobble_hat_waves_back(c)
    if c["hair_style"] == "welding_cap_plait":
        back = _welding_cap_plait_back(c)
    if c["hair_style"] == "finger_wave_bob":
        back = _finger_wave_bob_back(c)
    if c["hair_style"] == "silver_streak_layers":
        back = _silver_streak_layers_back(c)
    if c["hair_style"] == "low_chignon":
        h = c["hair"]
        back = (f'<ellipse cx="318" cy="376" rx="34" ry="28" fill="{h}"/>'
                f'<path d="M296 366 Q318 350 344 368 M298 384 Q320 370 346 384" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.14" stroke-linecap="round"/>'
                f'<path d="M290 352 Q296 372 292 392" stroke="{c["accent"]}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    ear = f'<circle cx="122" cy="324" r="10" fill="none" stroke="{c["earrings"]}" stroke-width="4"/><circle cx="318" cy="324" r="10" fill="none" stroke="{c["earrings"]}" stroke-width="4"/>' if c.get("earrings") else ''
    if c.get("earrings_stud"): ear = f'<circle cx="122" cy="322" r="5" fill="{c["earrings_stud"]}"/><circle cx="318" cy="322" r="5" fill="{c["earrings_stud"]}"/>'
    if c.get("earpiece"):
        ep = c["earpiece"]
        ear += (f'<path d="M322 312 C334 330 326 344 330 360 C334 376 324 388 330 404 C334 418 326 430 332 446" stroke="#D9DEE6" stroke-width="2.5" fill="none" opacity="0.9"/>'
                f'<path d="M325 320 C330 330 326 338 329 346" stroke="#D9DEE6" stroke-width="5" fill="none" stroke-dasharray="1.5 2.5" opacity="0.9"/>'
                f'<ellipse cx="318" cy="306" rx="7" ry="9" fill="{ep}"/><circle cx="317" cy="304" r="2.5" fill="#5A6070"/>')
    return f'''{back}
    <circle cx="124" cy="302" r="16" fill="{c["skin_shade"]}"/><circle cx="316" cy="302" r="16" fill="{c["skin_shade"]}"/>
    <ellipse cx="220" cy="290" rx="96" ry="108" fill="{c["skin"]}"/>
    {hair}{ear}
    <path d="M160 262 Q178 251 196 259" stroke="{c["hair"]}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M244 259 Q262 251 280 262" stroke="{c["hair"]}" stroke-width="6" fill="none" stroke-linecap="round"/>
    {beard}
    {eyes}
    {glasses}
    <path d="M216 320 Q222 328 229 321" stroke="{c["skin_shade"]}" stroke-width="3.5" fill="none" stroke-linecap="round"/>
    <ellipse cx="150" cy="334" rx="14" ry="8" fill="#F29B8E" opacity="{blush}"/><ellipse cx="290" cy="334" rx="14" ry="8" fill="#F29B8E" opacity="{blush}"/>
    {''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="#C98A64" opacity="0.75"/>' for x, y in ((150, 318), (160, 326), (170, 316), (178, 328), (262, 316), (272, 326), (284, 318), (290, 328), (206, 300), (234, 300))) if c.get("freckles") else ''}
    {MOUTHS[mouth]}'''

def _hollyhock(x, y0, y1, cols, r=3.4):
    """Hollyhock spike: stem from (x, y0) up to (x, y1) with cup-shaped blooms getting smaller towards the tip."""
    m = f'<path d="M{x} {y0} L{x} {y1}" stroke="#4E7A3A" stroke-width="1.6"/>'
    m += f'<path d="M{x} {y0 - 4} q-7 -1 -8 -6 q6 -1 8 4 M{x} {y0 - 8} q7 -1 8 -6 q-6 -1 -8 4" fill="#5E9450"/>'
    n = max(3, int((y0 - y1) / (r * 1.7)))
    for i in range(n):
        t = i / (n - 1); y = y0 - 10 - t * (y0 - y1 - 10); rr = r * (1 - 0.55 * t); dx = (-1 if i % 2 else 1) * rr * 0.35
        m += f'<circle cx="{x + dx:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{cols[i % len(cols)]}"/>'
        if rr > 2: m += f'<circle cx="{x + dx:.1f}" cy="{y:.1f}" r="{rr * 0.32:.1f}" fill="#F6D86B"/>'
    return m

def _pot(x, yb, w, h, col="#C8683E", rim="#D97C50"):
    """Terracotta pot standing on yb, left edge x."""
    return (f'<path d="M{x + w*0.12:.1f} {yb - h*0.78:.1f} L{x + w*0.88:.1f} {yb - h*0.78:.1f} L{x + w*0.8:.1f} {yb} L{x + w*0.2:.1f} {yb} Z" fill="{col}"/>'
            f'<rect x="{x}" y="{yb - h}" width="{w}" height="{h*0.24:.1f}" rx="1.2" fill="{rim}"/>'
            f'<path d="M{x + w*0.2:.1f} {yb - h*0.7:.1f} L{x + w*0.26:.1f} {yb - 2}" stroke="#FFFFFF" stroke-width="1.4" opacity="0.18" stroke-linecap="round"/>')

def _potting_shed(c):
    a = c["accent"]; o = c["outfit"]
    pink = ["#D9567A", "#F08FAB", "#B8325A"]
    # honey timber planks, vertical, with gaps and a few knots
    planks = ''.join(f'<rect x="{x}" y="0" width="1.6" height="292" fill="#8A5A30" opacity="0.45"/>' for x in range(0, PW, 30))
    planks += ''.join(f'<rect x="{x + 2}" y="0" width="5" height="292" fill="#FFFFFF" opacity="0.07"/>' for x in range(0, PW, 30))
    planks += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="4" fill="none" stroke="#9A6A3C" stroke-width="1" opacity="0.6"/>' for x, y in ((46, 222), (136, 104), (316, 60), (404, 268), (288, 162), (14, 92)))
    glow = '<circle cx="220" cy="250" r="168" fill="#FFF3DA" opacity="0.28"/>'
    # window onto the garden (top left): sky, a tree on a slope, striped lawn, hollyhock border
    win = ('<defs><linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE0F0"/><stop offset="1" stop-color="#EEF6E4"/></linearGradient>'
           '<clipPath id="gwin"><rect x="12" y="22" width="102" height="122"/></clipPath></defs>'
           '<rect x="6" y="16" width="114" height="134" rx="4" fill="#7E9A6A"/>'
           '<g clip-path="url(#gwin)"><rect x="12" y="22" width="102" height="122" fill="url(#gsky)"/>'
           '<circle cx="30" cy="40" r="7" fill="#FFF1C2"/><circle cx="30" cy="40" r="11" fill="#FFF1C2" opacity="0.35"/>'
           '<path d="M12 98 C40 86 74 70 114 58 L114 144 L12 144 Z" fill="#A9CB82"/>'
           '<path d="M30 92 C54 82 80 72 108 64" stroke="#C9DDA2" stroke-width="2" fill="none" opacity="0.7"/>'
           '<rect x="89" y="56" width="4" height="18" fill="#6B4A32"/>'
           '<circle cx="91" cy="50" r="12" fill="#5E9450"/><circle cx="82" cy="56" r="8" fill="#6FA45C"/><circle cx="100" cy="55" r="8" fill="#4F8444"/>'
           '<path d="M12 110 C44 100 82 98 114 102 L114 144 L12 144 Z" fill="#82B460"/>'
           + ''.join(f'<path d="M{x} 144 L{x + 14} 101 L{x + 26} 101 L{x + 12} 144 Z" fill="#9CC878" opacity="0.55"/>' for x in (8, 46, 84))
           + '<rect x="12" y="132" width="102" height="12" fill="#6B4A32"/>'
           + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{g}"/>' for x, y, r, g in ((24, 132, 7, "#4F8444"), (58, 133, 8, "#5E9450"), (92, 132, 7, "#4F8444"), (108, 134, 6, "#6FA45C")))
           + _hollyhock(18, 136, 100, pink) + _hollyhock(34, 136, 92, ["#F4F0E6", "#F08FAB"]) + _hollyhock(74, 136, 96, pink[::-1]) + _hollyhock(100, 136, 104, ["#B8325A", "#D9567A"])
           + ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="{col}"/>' for x, y, col in ((46, 128, "#F6D86B"), (52, 131, "#FFFFFF"), (86, 129, "#F6D86B"), (62, 127, "#B9A3E0")))
           + '</g><path d="M63 22 L63 144 M12 82 L114 82" stroke="#7E9A6A" stroke-width="4"/>'
           '<rect x="2" y="148" width="122" height="7" rx="2" fill="#6A8657"/>')
    # hanging sign (top centre)
    sign = ('<path d="M162 8 L156 28 M278 8 L284 28" stroke="#6B4A2E" stroke-width="1.6"/><circle cx="162" cy="8" r="2.4" fill="#5A5048"/><circle cx="278" cy="8" r="2.4" fill="#5A5048"/>'
            '<rect x="142" y="26" width="156" height="54" rx="9" fill="#3F5A36" stroke="#2C4126" stroke-width="2.5"/>'
            '<rect x="147" y="31" width="146" height="44" rx="6" fill="none" stroke="#F5EBD6" stroke-width="0.8" opacity="0.4"/>'
            + _hollyhock(166, 72, 36, pink, r=4.6)
            + '<text x="236" y="54" font-family="Inter" font-weight="800" font-size="13" fill="#F5EBD6" text-anchor="middle" letter-spacing="0.6">HOLLYHOCK</text>'
            f'<text x="236" y="67" font-family="Inter" font-weight="800" font-size="7" fill="#F2A0B8" text-anchor="middle" letter-spacing="3">GARDENS</text>')
    # chalkboard garden year (top right)
    cb = ('<rect x="322" y="16" width="112" height="118" rx="4" fill="#8A5A34"/><rect x="328" y="22" width="100" height="106" rx="2" fill="#2E3B33"/>'
          '<text x="378" y="36" font-family="Inter" font-weight="800" font-size="8" fill="#F3EFE4" text-anchor="middle" letter-spacing="1">GARDEN YEAR</text>'
          '<path d="M342 40 Q360 43 378 40 T414 40" stroke="#F2A0B8" stroke-width="1.4" fill="none" opacity="0.85" stroke-linecap="round"/>')
    for i, mth in enumerate("JFMAMJJASOND"):
        cx = 341 + (i % 4) * 25; cy = 56 + (i // 4) * 23
        cb += f'<rect x="{cx - 10}" y="{cy - 9}" width="20" height="19" rx="2" fill="none" stroke="#F3EFE4" stroke-width="0.8" opacity="0.35"/>'
        cb += f'<text x="{cx - 1.5}" y="{cy + 4}" font-family="Inter" font-weight="800" font-size="9" fill="#F3EFE4" text-anchor="middle">{mth}</text>'
        if i in (2, 3, 4, 8, 9):
            cb += f'<path d="M{cx + 3} {cy + 5} l2 2.4 l4.4 -6" stroke="#9BD47A" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        if i == 11:
            cb += f'<ellipse cx="{cx}" cy="{cy}" rx="10" ry="9.5" fill="none" stroke="#F2A0B8" stroke-width="1.6"/>'
    cb += ('<rect x="326" y="134" width="104" height="5" rx="1.5" fill="#6E4628"/><rect x="340" y="131" width="12" height="3" rx="1.2" fill="#F3EFE4"/><rect x="358" y="131" width="9" height="3" rx="1.2" fill="#F2A0B8"/>')
    # peg rail with a trowel and a rake (right)
    tools = ('<rect x="368" y="150" width="72" height="7" rx="2" fill="#7A4E2C"/>'
             + ''.join(f'<circle cx="{x}" cy="153.5" r="2.4" fill="#4A3020"/>' for x in (384, 418))
             + '<rect x="380" y="156" width="8" height="28" rx="3.5" fill="#B5743E"/><circle cx="384" cy="160" r="1.6" fill="#5A3A22"/>'
             '<rect x="381" y="183" width="6" height="6" fill="#9AA0A6"/><path d="M384 189 L384 196" stroke="#8A9096" stroke-width="3"/>'
             '<path d="M375 196 L393 196 Q392 216 384 228 Q376 216 375 196 Z" fill="#B9C0C6"/><path d="M384 198 L384 222" stroke="#8A9096" stroke-width="1.2"/>'
             '<path d="M418 156 L418 284" stroke="#B5743E" stroke-width="5" stroke-linecap="round"/>'
             '<rect x="402" y="160" width="32" height="5" rx="1.5" fill="#7E868E"/>'
             + ''.join(f'<path d="M{x} 165 L{x} 176" stroke="#7E868E" stroke-width="2.2" stroke-linecap="round"/>' for x in range(404, 434, 4))
             + '<path d="M416 158 L418 160 L420 158" stroke="#7E868E" stroke-width="2" fill="none"/>'
             '<circle cx="434" cy="176" r="0" fill="none"/>')
    # shelf with terracotta pots and seed packets (left)
    shelf = ('<rect x="0" y="190" width="98" height="7" rx="1.5" fill="#8A5A34"/><rect x="0" y="197" width="98" height="2" fill="#6E4628"/>'
             '<path d="M14 199 L14 212 L26 199 Z M80 199 L80 212 L68 199 Z" fill="#6E4628"/>'
             + _pot(6, 190, 30, 20) + _pot(8, 178, 26, 18, "#BE5F36", "#D07148") + _pot(10, 167, 22, 15, "#C8683E", "#DA7E52")
             + _pot(40, 190, 22, 17, "#B85A34", "#CC6E44")
             + '<path d="M51 174 C51 166 50 160 51 154" stroke="#4E7A3A" stroke-width="1.6" fill="none"/>'
             '<path d="M51 162 Q43 158 42 152 Q49 153 51 160 Z M51 158 Q59 152 60 146 Q53 148 51 156 Z" fill="#6FA45C"/>'
             '<g transform="rotate(-8 74 176)"><rect x="64" y="160" width="18" height="28" rx="1.5" fill="#F6EEDC"/><rect x="64" y="160" width="18" height="6" fill="#D9567A"/>'
             '<circle cx="73" cy="175" r="4.5" fill="#F08FAB"/><circle cx="73" cy="175" r="1.6" fill="#F6D86B"/><rect x="67" y="182" width="12" height="2" rx="1" fill="#8A8070"/></g>'
             '<g transform="rotate(6 88 178)"><rect x="80" y="164" width="16" height="25" rx="1.5" fill="#F6EEDC"/><rect x="80" y="164" width="16" height="6" fill="#5E8C3E"/>'
             '<path d="M88 184 L88 176 M88 178 Q83 175 82 172 Q86 172 88 176 M88 177 Q93 174 94 171 Q90 171 88 175" stroke="#4E7A3A" stroke-width="1.4" fill="#6FA45C"/><rect x="82" y="185" width="12" height="2" rx="1" fill="#8A8070"/></g>')
    # potting bench
    bench = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#7E5230"/>'
             + ''.join(f'<rect x="0" y="{y}" width="{PW}" height="1.5" fill="#5E3A20" opacity="0.6"/>' for y in (330, 372, 414))
             + f'<rect x="0" y="282" width="{PW}" height="11" fill="#A8743F"/><rect x="0" y="282" width="{PW}" height="2.5" fill="#C08A52"/><rect x="0" y="293" width="{PW}" height="4" fill="#5E3A20"/>'
             + ''.join(f'<ellipse cx="{x}" cy="{285}" rx="{r}" ry="1.4" fill="#4A3424" opacity="0.55"/>' for x, r in ((104, 5), (114, 2.5), (330, 4), (342, 2)))
             )
    # watering can and a seedling plug tray (left on the bench)
    can = ('<path d="M34 254 C34 230 76 230 76 254" stroke="#466E5C" stroke-width="5" fill="none" stroke-linecap="round"/>'
           '<path d="M36 266 L12 236" stroke="#5E8C74" stroke-width="6" stroke-linecap="round"/>'
           '<g transform="rotate(-40 10 234)"><rect x="3" y="229" width="14" height="10" rx="3" fill="#466E5C"/>'
           + ''.join(f'<circle cx="{5 + i * 3.4:.1f}" cy="229.5" r="0.9" fill="#2E4A3E"/>' for i in range(4)) + '</g>'
           '<rect x="30" y="248" width="52" height="36" rx="6" fill="#5E8C74"/><rect x="30" y="252" width="52" height="4" fill="#466E5C"/>'
           '<rect x="35" y="258" width="6" height="22" rx="3" fill="#FFFFFF" opacity="0.18"/>'
           '<ellipse cx="56" cy="248" rx="16" ry="3" fill="#466E5C"/>')
    # tablet with this week's jobs and a mug (right on the bench)
    jobs = (("MOW · 6 LAWNS", 1), ("PRUNE ROSES", 1), ("PLANT BULBS", 0), ("QUOTE: SLOPE", 0))
    tab = ('<g transform="translate(6 4) rotate(-4 376 254)"><rect x="338" y="224" width="74" height="56" rx="5" fill="#22262E"/>'
           '<rect x="342" y="228" width="66" height="48" rx="2" fill="#F7F8F3"/>'
           f'<rect x="342" y="228" width="66" height="10" rx="2" fill="{o}"/><rect x="342" y="233" width="66" height="5" fill="{o}"/>'
           '<text x="375" y="235.4" font-family="Inter" font-weight="800" font-size="4.8" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">JOBS THIS WEEK</text>')
    for k, (job, done) in enumerate(jobs):
        y = 245 + k * 8.4
        tab += f'<rect x="346" y="{y - 4:.1f}" width="5" height="5" rx="1" fill="{"#5E8C3E" if done else "none"}" stroke="#5E8C3E" stroke-width="0.9"/>'
        if done: tab += f'<path d="M347.2 {y - 1.6:.1f} l1.4 1.6 l2.4 -3" stroke="#FFFFFF" stroke-width="0.9" fill="none"/>'
        tab += f'<text x="355" y="{y:.1f}" font-family="Inter" font-weight="700" font-size="4.6" fill="{"#8A9088" if done else "#2B3028"}">{job}</text>'
    tab += '</g>'
    mug = (f'<rect x="416" y="262" width="18" height="21" rx="3" fill="#F3E6CF"/><path d="M434 267 Q441 272 434 279" stroke="#F3E6CF" stroke-width="3" fill="none"/>'
           f'<circle cx="425" cy="272" r="3.4" fill="{a}"/><circle cx="425" cy="272" r="1.2" fill="#F6D86B"/>'
           '<path d="M421 258 q-3 -5 0 -9 M428 258 q-3 -5 0 -9" stroke="#FFFFFF" stroke-width="1.4" fill="none" opacity="0.6" stroke-linecap="round"/>')
    return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{planks}{glow}{win}{sign}{cb}{tools}{shelf}{bench}{can}{tab}{mug}'''

def _canvas_gilet(c):
    o = c["outfit"]; sh = c["outfit_shade"]; g = c["gilet"]; gs = c["gilet_shade"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    gL = "M120 456 C140 450 160 447 170 446 L184 472 C190 530 194 590 196 640 L94 640 C98 600 102 560 100 530 C98 500 104 474 120 456 Z"
    canvas = ''.join(f'<path d="M{x} 440 L{x + 200} 640" stroke="{gs}" stroke-width="1" opacity="0.18"/>' for x in range(-100, 420, 7))
    # secateurs + pencil peeking out of the right chest pocket (drawn before the pocket front)
    sec = ('<g transform="translate(296 532) rotate(-10)">'
           '<path d="M-6 -14 L-10 4 L-3 4 L-1 -14 Z" fill="#C8402E"/><path d="M1 -14 L4 4 L11 4 L6 -14 Z" fill="#A8321F"/>'
           '<path d="M-3 -14 C-8 -26 -4 -40 5 -46 C5 -36 5 -26 2 -14 Z" fill="#D5DBE0" stroke="#8A9298" stroke-width="0.8"/>'
           '<path d="M1 -14 C8 -22 10 -32 7 -40 C3 -32 1 -24 -2 -16 Z" fill="#7E868E"/>'
           '<circle cx="0" cy="-14" r="3.2" fill="#5A6066"/><circle cx="0" cy="-14" r="1.2" fill="#C9CED3"/></g>')
    pencil = ('<g transform="rotate(6 318 520)"><rect x="314" y="496" width="6" height="36" fill="#F2C14E"/><rect x="314" y="496" width="2" height="36" fill="#FFFFFF" opacity="0.3"/>'
              '<rect x="313.5" y="491" width="7" height="6" fill="#B9BEC4"/><rect x="314" y="485" width="6" height="7" rx="2" fill="#E98AA0"/></g>')
    pocket = lambda x: (f'<rect x="{x}" y="532" width="50" height="46" rx="3" fill="{g}" stroke="{gs}" stroke-width="2.4"/>'
                        f'<path d="M{x + 3} 542 L{x + 47} 542" stroke="{gs}" stroke-width="1" stroke-dasharray="3 2" opacity="0.8"/>'
                        f'<path d="M{x + 25} 532 L{x + 25} 578" stroke="{gs}" stroke-width="1.6" opacity="0.6"/>')
    return f"""
    <defs><clipPath id="cgT"><path d="{torso}"/></clipPath><clipPath id="cgL"><path d="{gL}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M34 640 L34 566 C38 522 66 494 98 482 L104 640 Z M406 640 L406 566 C402 522 374 494 342 482 L336 640 Z" fill="{sh}" opacity="0.7"/>
    <path d="M72 640 C76 600 84 572 96 548 M368 640 C364 600 356 572 344 548" stroke="{sh}" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M194 450 L220 488 L246 450 Z" fill="{c["skin_shade"]}"/>
    <path d="M220 488 L220 640" stroke="{sh}" stroke-width="2.2"/>
    {''.join(f'<circle cx="226" cy="{y}" r="2.6" fill="#E8E2CC"/>' for y in (514, 556, 598))}
    <g clip-path="url(#cgT)">
      <path d="{gL}" fill="{g}"/><g transform="matrix(-1 0 0 1 440 0)"><path d="{gL}" fill="{g}"/></g>
      <g clip-path="url(#cgL)">{canvas}</g><g transform="matrix(-1 0 0 1 440 0)"><g clip-path="url(#cgL)">{canvas}</g></g>
      <path d="M170 446 L184 472 C190 530 194 590 196 640 M270 446 L256 472 C250 530 246 590 244 640" stroke="#7E5A26" stroke-width="5" fill="none"/>
      <path d="M120 456 C104 474 98 500 100 530 C102 560 98 600 94 640 M320 456 C336 474 342 500 340 530 C338 560 342 600 346 640" stroke="#7E5A26" stroke-width="4" fill="none"/>
      <path d="M176 470 C182 530 186 590 188 640 M264 470 C258 530 254 590 252 640" stroke="#F3E2B8" stroke-width="1" stroke-dasharray="3 3" fill="none" opacity="0.6"/>
      <path d="M100 600 L190 596 M340 600 L250 596" stroke="{gs}" stroke-width="2" opacity="0.7"/>
    </g>
    <path d="M172 440 L154 482 L204 472 L220 488 L194 450 Z" fill="{o}" stroke="{sh}" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M268 440 L286 482 L236 472 L220 488 L246 450 Z" fill="{o}" stroke="{sh}" stroke-width="2.6" stroke-linejoin="round"/>
    {sec}{pencil}
    {pocket(116)}{pocket(274)}
    <path d="M114 530 L168 530 L166 546 L116 546 Z M272 530 L326 530 L324 546 L274 546 Z" fill="{gs}"/>
    <circle cx="141" cy="539" r="2.4" fill="#5A4426"/>
    <rect x="118" y="486" width="62" height="32" rx="4" fill="#F1E8D2" stroke="#7E5A26" stroke-width="1.6"/>
    <rect x="120.5" y="488.5" width="57" height="27" rx="3" fill="none" stroke="{a}" stroke-width="0.8" stroke-dasharray="2 1.4"/>
    <g transform="translate(128 502)"><path d="M0 10 L0 -9" stroke="#4E7A3A" stroke-width="1.3"/>
      <circle cx="0.8" cy="5" r="3.4" fill="{a}"/><circle cx="-0.6" cy="-0.6" r="3" fill="#F08FAB"/><circle cx="0.6" cy="-5.6" r="2.4" fill="{a}"/><circle cx="0" cy="-9.2" r="1.6" fill="#F08FAB"/>
      <circle cx="0.8" cy="5" r="1.1" fill="#F6D86B"/><circle cx="-0.6" cy="-0.6" r="1" fill="#F6D86B"/></g>
    <text x="156" y="499" font-family="Inter" font-weight="800" font-size="5.6" fill="#3F5A36" text-anchor="middle" letter-spacing="0.3">HOLLYHOCK</text>
    <text x="156" y="511" font-family="Inter" font-weight="800" font-size="9" fill="#B8325A" text-anchor="middle" letter-spacing="1">MEI</text>"""

def _sun_hat(c):
    s = c["straw"]; ss = c["straw_shade"]; b = c["band"]; h = c["hair"]; hl = c["hair_light"]
    crown = "M136 218 C132 178 154 134 220 132 C286 134 308 178 304 218 Z"
    brim = ("M70 226 C74 202 144 190 220 190 C296 190 366 202 370 226 C364 240 324 240 294 236 "
            "C266 233 244 238 220 238 C196 238 174 233 146 236 C116 240 76 240 70 226 Z")
    weave_c = ''.join(f'<path d="M126 {y} Q220 {y - 14} 314 {y}" stroke="{ss}" stroke-width="1.3" fill="none" opacity="0.7"/>' for y in range(150, 214, 7))
    weave_c += ''.join(f'<path d="M{x} 120 L{x + (x - 220) * 0.12:.0f} 220" stroke="{ss}" stroke-width="0.9" opacity="0.45"/>' for x in range(146, 300, 9))
    weave_b = ''.join(f'<ellipse cx="220" cy="214" rx="{rx}" ry="{rx * 0.2:.1f}" fill="none" stroke="{ss}" stroke-width="1.1" opacity="0.6"/>' for rx in range(98, 152, 8))
    weave_b += ''.join(f'<path d="M{220 + 100*math.cos(math.radians(t)):.1f} {214 + 20*math.sin(math.radians(t)):.1f} L{220 + 150*math.cos(math.radians(t)):.1f} {214 + 30*math.sin(math.radians(t)):.1f}" stroke="{ss}" stroke-width="0.8" opacity="0.45"/>' for t in range(0, 360, 12))
    side = (f'<path d="M126 306 C116 270 120 244 134 226 L160 226 C148 246 140 272 140 306 C136 312 130 312 126 306 Z" fill="{h}"/>'
            f'<path d="M132 292 C130 270 134 250 144 236" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.8" stroke-linecap="round"/>')
    return (side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
            # tucked side-swept fringe just below the brim, kept above the eyebrows
            f'<path d="M150 236 C176 240 206 242 236 238 C214 246 186 248 158 246 Z" fill="{h}"/>'
            # soft shadow of the brim on the forehead
            f'<path d="M134 236 C170 248 270 248 306 236 L306 230 L134 230 Z" fill="{c["skin_shade"]}" opacity="0.45"/>'
            f'<defs><clipPath id="shB"><path d="{brim}"/></clipPath><clipPath id="shC"><path d="{crown}"/></clipPath></defs>'
            f'<path d="{brim}" fill="{s}"/><g clip-path="url(#shB)">{weave_b}'
            f'<path d="M60 232 C110 244 170 232 220 240 C270 232 330 244 380 232 L380 250 L60 250 Z" fill="{ss}" opacity="0.8"/></g>'
            f'<path d="{brim}" fill="none" stroke="{ss}" stroke-width="2"/>'
            f'<path d="{crown}" fill="{s}"/><g clip-path="url(#shC)">{weave_c}'
            f'<path d="M270 140 C296 158 306 190 306 218 L284 218 C288 186 284 156 270 128 Z" fill="{ss}" opacity="0.35"/></g>'
            f'<path d="M134 196 C170 186 270 186 306 196 L306 218 C270 210 170 210 134 218 Z" fill="{b}"/>'
            f'<path d="M134 200 C170 190 270 190 306 200" stroke="#FFFFFF" stroke-width="1.2" fill="none" opacity="0.2"/>'
            f'<path d="M286 200 L296 230 L302 226 L294 200 Z M294 200 L310 226 L314 220 L300 198 Z" fill="{b}"/>'
            f'<ellipse cx="290" cy="203" rx="7" ry="6" fill="#8E3D20"/>'
            + _hollyhock(156, 212, 172, ["#D9567A", "#F08FAB"], r=4.6)
            + f'<path d="M170 146 C192 136 230 134 256 140" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.22" stroke-linecap="round"/>')

def _sun_hat_back(c):
    h = c["hair"]; hl = c["hair_light"]
    # low ponytail swept forward over her left shoulder
    return (f'<path d="M296 300 C322 300 338 326 340 358 C342 398 330 440 332 478 C316 472 306 450 308 420 C310 392 314 362 296 336 Z" fill="{h}"/>'
            f'<path d="M326 330 C334 350 334 380 326 410 M322 430 C318 448 320 462 326 472" stroke="{hl}" stroke-width="3" fill="none" opacity="0.8" stroke-linecap="round"/>'
            f'<ellipse cx="324" cy="352" rx="12" ry="5" fill="{c["band"]}" transform="rotate(8 324 352)"/>')

def _station_crew_room(c):
    a = c["accent"]; o = c["outfit"]
    # painted block wall
    blocks = ''.join(f'<rect x="0" y="{y}" width="{PW}" height="1.4" fill="#8E9AA3" opacity="0.35"/>' for y in range(18, 292, 22))
    blocks += ''.join(f'<rect x="{x + (22 if (y // 22) % 2 else 0)}" y="{y}" width="1.4" height="22" fill="#8E9AA3" opacity="0.3"/>' for y in range(18, 290, 22) for x in range(0, PW, 44))
    glow = '<circle cx="220" cy="250" r="168" fill="#FFFFFF" opacity="0.22"/>'
    # window onto the station forecourt at dusk with a parked ambulance (generic, no service name)
    win = ('<defs><linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B4C7A"/><stop offset="0.6" stop-color="#E9A27A"/><stop offset="1" stop-color="#F4C98E"/></linearGradient>'
           '<clipPath id="pwin"><rect x="12" y="22" width="102" height="122"/></clipPath></defs>'
           '<rect x="6" y="16" width="114" height="134" rx="4" fill="#5D6872"/>'
           '<g clip-path="url(#pwin)"><rect x="12" y="22" width="102" height="122" fill="url(#psky)"/>'
           '<circle cx="96" cy="44" r="1.2" fill="#FFFFFF"/><circle cx="34" cy="34" r="1" fill="#FFFFFF"/>'
           '<rect x="12" y="96" width="102" height="48" fill="#6E747C"/><path d="M12 120 L114 120" stroke="#F2D04A" stroke-width="1.6" stroke-dasharray="8 6"/>'
           # ambulance: box body + cab, yellow with green chequer band
           '<rect x="22" y="70" width="58" height="44" rx="3" fill="#F3E04A"/><path d="M80 82 L96 82 L106 98 L106 114 L80 114 Z" fill="#F3E04A"/>'
           '<path d="M83 85 L95 85 L102 97 L83 97 Z" fill="#2F3A4A"/>'
           + ''.join(f'<rect x="{22 + i * 7}" y="{100 + (i % 2) * 4}" width="7" height="4" fill="#2E8B57"/>' for i in range(12))
           + ''.join(f'<rect x="{22 + i * 7}" y="{104 - (i % 2) * 4}" width="7" height="4" fill="#1D3A8A"/>' for i in range(12))
           + '<rect x="46" y="80" width="12" height="12" fill="#2E8B57"/><rect x="50" y="76" width="4" height="20" fill="#FFFFFF"/><rect x="42" y="84" width="20" height="4" fill="#FFFFFF"/>'
           '<rect x="38" y="66" width="12" height="5" rx="1.5" fill="#3D7BFF"/><circle cx="44" cy="66" r="9" fill="#5B9BFF" opacity="0.25"/>'
           '<circle cx="36" cy="115" r="6" fill="#22262C"/><circle cx="36" cy="115" r="2.4" fill="#8A9096"/><circle cx="92" cy="115" r="6" fill="#22262C"/><circle cx="92" cy="115" r="2.4" fill="#8A9096"/>'
           '</g><path d="M63 22 L63 144 M12 82 L114 82" stroke="#5D6872" stroke-width="4"/>'
           '<rect x="2" y="148" width="122" height="7" rx="2" fill="#4C565F"/>')
    # station sign (top centre)
    sign = ('<rect x="146" y="24" width="148" height="52" rx="8" fill="#1F5F4A" stroke="#174A3A" stroke-width="2.5"/>'
            '<rect x="151" y="29" width="138" height="42" rx="5" fill="none" stroke="#FFFFFF" stroke-width="0.8" opacity="0.35"/>'
            '<g transform="translate(170 50)"><circle r="13" fill="#FFFFFF"/><rect x="-3.5" y="-9" width="7" height="18" fill="#1F5F4A"/><rect x="-9" y="-3.5" width="18" height="7" fill="#1F5F4A"/></g>'
            '<text x="236" y="50" font-family="Inter" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">FERNBROOK</text>'
            f'<text x="236" y="63" font-family="Inter" font-weight="800" font-size="6.2" fill="{a}" text-anchor="middle" letter-spacing="1.6">CREW ROOM</text>')
    # lockers (right)
    lock = '<rect x="328" y="10" width="116" height="274" fill="#7F8E9A"/>'
    for i, (x, name) in enumerate(((332, "JOEL"), (370, "BEA"), (408, "AMIRA"))):
        lock += (f'<rect x="{x}" y="14" width="34" height="268" rx="2" fill="#A9B6C0" stroke="#7F8E9A" stroke-width="1"/>'
                 + ''.join(f'<rect x="{x + 8}" y="{y}" width="18" height="2" rx="1" fill="#7F8E9A"/>' for y in (24, 29, 34, 39))
                 + f'<rect x="{x + 5}" y="48" width="24" height="9" rx="1.5" fill="#FFFFFF"/>'
                 f'<text x="{x + 17}" y="54.6" font-family="Inter" font-weight="800" font-size="{5 if len(name) < 5 else 4.2}" fill="#2B3440" text-anchor="middle">{name}</text>'
                 f'<rect x="{x + 27}" y="140" width="3" height="16" rx="1.5" fill="#5D6872"/>')
    # rota sheet taped to JOEL's locker: night block
    rota = ('<g transform="rotate(-3 349 110)"><rect x="333" y="66" width="32" height="64" rx="1" fill="#FFFDF4"/>'
            f'<rect x="333" y="66" width="32" height="9" fill="{o}"/><text x="349" y="72.6" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle">ROTA</text>'
            '<rect x="343" y="63" width="12" height="5" fill="#F2E7B8" opacity="0.85"/>')
    for k, (d, s) in enumerate(zip("MTWTFSS", ("E", "E", "L", "N", "N", "N", "N"))):
        y = 82 + k * 6.6; col = "#3B4C7A" if s == "N" else "#8A9298"
        rota += (f'<text x="337" y="{y:.1f}" font-family="Inter" font-weight="700" font-size="4.6" fill="#5D6872">{d}</text>'
                 f'<rect x="346" y="{y - 4.6:.1f}" width="15" height="5.4" rx="1" fill="{col}" opacity="{1 if s == "N" else 0.35}"/>'
                 f'<text x="353.5" y="{y - 0.2:.1f}" font-family="Inter" font-weight="800" font-size="4.2" fill="#FFFFFF" text-anchor="middle">{s}</text>')
    rota += '</g>'
    # sticker on BEA's locker, a hi-vis jacket hanging on AMIRA's
    lock += f'<circle cx="387" cy="96" r="8" fill="{a}"/><path d="M383 96 l3 3 l5 -6" stroke="#FFFFFF" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    # noticeboard below the window (left)
    nb = ('<rect x="6" y="164" width="104" height="96" rx="3" fill="#B98D5E"/><rect x="11" y="169" width="94" height="86" rx="2" fill="#D8B486"/>'
          + ''.join(f'<circle cx="{x}" cy="{y}" r="0.8" fill="#A67C50"/>' for x, y in ((20, 200), (40, 238), (66, 182), (90, 230), (54, 214), (98, 198)))
          + '<g transform="rotate(-4 34 190)"><rect x="16" y="174" width="38" height="32" fill="#FFFFFF"/><rect x="16" y="174" width="38" height="7" fill="#2E8B57"/>'
          '<text x="35" y="179.6" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" text-anchor="middle">WELLBEING</text>'
          '<path d="M35 199 C27 193 26 187 31 185 C33 184 35 186 35 188 C35 186 37 184 39 185 C44 187 43 193 35 199 Z" fill="#E36B6B"/>'
          '<rect x="20" y="201" width="30" height="1.6" fill="#B0B6BC"/></g>'
          '<g transform="rotate(3 80 188)"><rect x="60" y="174" width="40" height="30" fill="#FFF3B0"/>'
          '<text x="80" y="183" font-family="Inter" font-weight="800" font-size="5" fill="#3B4C7A" text-anchor="middle">CPD</text>'
          '<text x="80" y="190" font-family="Inter" font-weight="700" font-size="3.8" fill="#5D6872" text-anchor="middle">TEACHING · THU</text>'
          '<rect x="66" y="194" width="28" height="1.5" fill="#C9B86A"/><rect x="66" y="198" width="20" height="1.5" fill="#C9B86A"/></g>'
          '<g transform="rotate(2 40 232)"><rect x="18" y="214" width="46" height="34" fill="#E6F0FA"/>'
          '<text x="41" y="222" font-family="Inter" font-weight="800" font-size="3.7" fill="#1D3A8A" text-anchor="middle">NO PATIENT DATA</text>'
          '<text x="41" y="228" font-family="Inter" font-weight="800" font-size="3.7" fill="#1D3A8A" text-anchor="middle">IN CHATBOTS</text>'
          '<rect x="24" y="234" width="34" height="1.5" fill="#9DB3CC"/><rect x="24" y="239" width="26" height="1.5" fill="#9DB3CC"/></g>'
          '<g transform="rotate(-5 86 232)"><rect x="70" y="214" width="30" height="34" fill="#FFFFFF"/><text x="85" y="223" font-family="Inter" font-weight="800" font-size="4.2" fill="#2B3440" text-anchor="middle">QUIZ</text>'
          + ''.join(f'<rect x="74" y="{227 + j * 5}" width="4" height="3" rx="0.6" fill="none" stroke="#2E8B57" stroke-width="0.7"/><rect x="80" y="{228 + j * 5}" width="16" height="1.4" fill="#B0B6BC"/>' for j in range(4))
          + '</g>'
          + ''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="{col}"/>' for x, y, col in ((35, 176, "#E36B6B"), (80, 176, "#3D7BFF"), (41, 216, a), (85, 216, "#2E8B57"))))
    # worktop + cupboards
    bench = (f'<rect x="0" y="292" width="{PW}" height="348" fill="#C9D2D8"/>'
             + ''.join(f'<rect x="{x}" y="300" width="1.5" height="340" fill="#9AA6AF"/>' for x in (110, 220, 330))
             + ''.join(f'<rect x="{x}" y="320" width="22" height="4" rx="2" fill="#7F8E9A"/>' for x in (84, 236, 344))
             + f'<rect x="0" y="282" width="{PW}" height="11" fill="#5D6872"/><rect x="0" y="282" width="{PW}" height="2.5" fill="#7F8C96"/><rect x="0" y="293" width="{PW}" height="4" fill="#3E474F"/>')
    # kettle and two mugs (left)
    kettle = ('<rect x="24" y="264" width="16" height="19" rx="3" fill="#2E8B57"/><path d="M40 268 Q46 273 40 279" stroke="#2E8B57" stroke-width="3" fill="none"/>'
              f'<rect x="54" y="266" width="15" height="17" rx="3" fill="{a}"/><path d="M69 270 Q74 274 69 279" stroke="{a}" stroke-width="3" fill="none"/>'
              '<path d="M30 258 q-3 -5 0 -9 M36 258 q-3 -5 0 -9" stroke="#FFFFFF" stroke-width="1.4" fill="none" opacity="0.7" stroke-linecap="round"/>'
              '<rect x="80" y="272" width="22" height="11" rx="2" fill="#C7533A"/><rect x="80" y="270" width="22" height="4" rx="1.5" fill="#A8432E"/>')
    # tablet with a revision quiz (right)
    tab = ('<g transform="translate(4 4) rotate(-4 376 254)"><rect x="336" y="222" width="78" height="58" rx="5" fill="#22262E"/>'
           '<rect x="340" y="226" width="70" height="50" rx="2" fill="#F5F7FA"/>'
           f'<rect x="340" y="226" width="70" height="10" rx="2" fill="{o}"/><rect x="340" y="231" width="70" height="5" fill="{o}"/>'
           '<text x="375" y="233.6" font-family="Inter" font-weight="800" font-size="4.8" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">REVISION QUIZ · 4/10</text>'
           '<rect x="345" y="241" width="60" height="2" rx="1" fill="#9AA6AF"/><rect x="345" y="246" width="44" height="2" rx="1" fill="#9AA6AF"/>')
    for k in range(3):
        y = 253 + k * 7.4; sel = k == 1
        tab += (f'<rect x="345" y="{y:.1f}" width="60" height="5.6" rx="1.5" fill="{"#DCF0E4" if sel else "#FFFFFF"}" stroke="{"#2E8B57" if sel else "#C9D2D8"}" stroke-width="0.7"/>'
                f'<circle cx="349" cy="{y + 2.8:.1f}" r="1.6" fill="{"#2E8B57" if sel else "none"}" stroke="#2E8B57" stroke-width="0.6"/>'
                f'<rect x="353" y="{y + 2:.1f}" width="{30 + k * 6}" height="1.6" fill="#8A9298"/>')
    tab += '</g>'
    radio = ('<rect x="418" y="250" width="16" height="33" rx="3" fill="#2B3440"/><rect x="421" y="254" width="10" height="8" rx="1" fill="#7FD1A8"/>'
             '<rect x="424" y="238" width="4" height="13" rx="1.5" fill="#2B3440"/>' + ''.join(f'<rect x="421" y="{y}" width="10" height="1.4" fill="#5D6872"/>' for y in (266, 270, 274)))
    return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{blocks}{glow}{win}{sign}{lock}{rota}{nb}{bench}{kettle}{tab}{radio}'''

def _paramedic_uniform(c):
    o = c["outfit"]; sh = c["outfit_shade"]; r = c["reflect"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="puT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M34 640 L34 566 C38 522 66 494 98 482 L104 640 Z M406 640 L406 566 C402 522 374 494 342 482 L336 640 Z" fill="{sh}" opacity="0.75"/>
    <g clip-path="url(#puT)">
      <rect x="0" y="600" width="{PW}" height="14" fill="{r}"/><rect x="0" y="604" width="{PW}" height="6" fill="#FFFFFF" opacity="0.55"/>
      <path d="M40 520 L130 470" stroke="{r}" stroke-width="10"/><path d="M400 520 L310 470" stroke="{r}" stroke-width="10"/>
      <path d="M40 520 L130 470 M400 520 L310 470" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>
    </g>
    <rect x="96" y="462" width="54" height="12" rx="3" fill="{sh}" transform="rotate(-20 123 468)"/>
    <rect x="290" y="462" width="54" height="12" rx="3" fill="{sh}" transform="rotate(20 317 468)"/>
    <rect x="108" y="464" width="22" height="7" rx="1.5" fill="{a}" transform="rotate(-20 123 468)"/>
    <rect x="310" y="464" width="22" height="7" rx="1.5" fill="{a}" transform="rotate(20 317 468)"/>
    <path d="M194 450 L220 486 L246 450 Z" fill="{c["skin_shade"]}"/>
    <path d="M172 440 L156 484 L206 474 L220 488 L194 450 Z" fill="{o}" stroke="{sh}" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M268 440 L284 484 L234 474 L220 488 L246 450 Z" fill="{o}" stroke="{sh}" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M220 488 L220 640" stroke="{sh}" stroke-width="2.4"/>
    {''.join(f'<circle cx="226" cy="{y}" r="2.6" fill="#1E3A2E"/>' for y in (514, 556))}
    <rect x="116" y="520" width="56" height="50" rx="3" fill="{o}" stroke="{sh}" stroke-width="2.4"/>
    <path d="M114 518 L174 518 L172 534 L116 534 Z" fill="{sh}"/>
    <rect x="268" y="520" width="56" height="50" rx="3" fill="{o}" stroke="{sh}" stroke-width="2.4"/>
    <path d="M266 518 L326 518 L324 534 L268 534 Z" fill="{sh}"/>
    <rect x="128" y="488" width="56" height="20" rx="3" fill="#F4F6F2"/>
    <text x="156" y="502" font-family="Inter" font-weight="800" font-size="7.6" fill="{sh}" text-anchor="middle" letter-spacing="0.4">PARAMEDIC</text>
    <g transform="rotate(-6 300 520)"><rect x="292" y="482" width="20" height="40" rx="4" fill="#2B3440"/><rect x="296" y="488" width="12" height="9" rx="1.5" fill="#7FD1A8"/>
      {''.join(f'<rect x="296" y="{y}" width="12" height="1.6" fill="#5D6872"/>' for y in (502, 506, 510))}
      <rect x="298" y="470" width="5" height="14" rx="2" fill="#2B3440"/><rect x="290" y="512" width="24" height="8" rx="2" fill="#3E474F"/></g>
    <path d="M304 474 C320 440 300 420 280 448" stroke="#2B3440" stroke-width="3" fill="none"/>
    <rect x="136" y="538" width="30" height="40" rx="3" fill="#FFFFFF" stroke="#C9D2D8" stroke-width="1"/>
    <rect x="136" y="538" width="30" height="8" rx="3" fill="{a}"/>
    <circle cx="151" cy="556" r="6" fill="{c["skin_shade"]}"/><rect x="141" y="565" width="20" height="3" rx="1" fill="#2B3440"/>
    <text x="151" y="574.4" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">JOEL</text>
    <path d="M151 538 L151 524" stroke="{a}" stroke-width="2.4"/>
    <rect x="282" y="510" width="5" height="26" rx="2" fill="#2B3440"/><rect x="281" y="508" width="7" height="5" rx="1" fill="#C9D2D8"/>"""

def _curly_fade(c):
    h = c["hair"]; hl = c["hair_light"]
    import math
    hair = (f'<path d="M130 292 C126 256 130 228 142 210 C150 236 144 266 140 296 Z M310 292 C314 256 310 228 298 210 C290 236 296 266 300 296 Z" fill="{h}" opacity="0.8"/>'
            f'<path d="M130 256 C120 190 150 136 220 130 C290 136 320 190 310 256 C302 224 266 204 220 204 C174 204 138 224 130 256 Z" fill="{h}"/>')
    pts = []
    for row, (y, x0, x1, n) in enumerate(((138, 176, 264, 5), (150, 156, 284, 7), (166, 146, 294, 8), (184, 140, 300, 9), (202, 146, 294, 8))):
        for k in range(n):
            pts.append((x0 + (x1 - x0) * k / (n - 1) + (4 if row % 2 else 0), y + (3 if k % 2 else -2)))
    hair += ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{(10, 11, 9.5)[i % 3]}" fill="{h}"/>' for i, (x, y) in enumerate(pts))
    hair += ''.join(f'<path d="M{x - 4:.0f} {y + 1:.0f} q4 -6 8 0" stroke="{hl}" stroke-width="2" fill="none" opacity="0.8" stroke-linecap="round"/>' for i, (x, y) in enumerate(pts) if i % 2 == 0)
    return hair

def _bluebell(x, y, k=1.0, col="#5B6FB8"):
    """Small bluebell stem with three nodding bells."""
    g = f'<path d="M{x} {y} C{x+2*k} {y-14*k} {x+8*k} {y-24*k} {x+16*k} {y-28*k}" stroke="#4E8A5A" stroke-width="{1.6*k}" fill="none" stroke-linecap="round"/>'
    for i, (dx, dy) in enumerate(((4, -12), (9, -20), (15, -27))):
        bx = x + dx * k; by = y + dy * k
        g += f'<path d="M{bx} {by} q{-3*k} {2*k} {-3*k} {6*k} q{3*k} {-1.4*k} {6*k} 0 q0 {-4*k} {-3*k} {-6*k} Z" fill="{col}"/>'
    return g

def _ops_office(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="240" r="170" fill="#FFFFFF" opacity="0.25"/>'
    # window onto the loading yard: white van with the company name, roll cages of folded linen
    win = ('<defs><linearGradient id="osky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CC7E8"/><stop offset="1" stop-color="#DDEEF7"/></linearGradient>'
           '<clipPath id="owin"><rect x="12" y="22" width="100" height="120"/></clipPath></defs>'
           '<rect x="6" y="16" width="112" height="132" rx="4" fill="#E9ECF1" stroke="#AEB6C4" stroke-width="2"/>'
           '<g clip-path="url(#owin)"><rect x="12" y="22" width="100" height="120" fill="url(#osky)"/>'
           '<ellipse cx="34" cy="40" rx="14" ry="5" fill="#FFFFFF" opacity="0.85"/><ellipse cx="84" cy="34" rx="10" ry="4" fill="#FFFFFF" opacity="0.7"/>'
           '<rect x="12" y="62" width="100" height="40" fill="#B9B2A6"/><rect x="12" y="62" width="100" height="4" fill="#9E978B"/>'
           + ''.join(f'<rect x="{x}" y="66" width="1" height="36" fill="#9E978B" opacity="0.6"/>' for x in (34, 58, 82, 106))
           + '<rect x="12" y="102" width="100" height="40" fill="#8C939C"/>'
           # van
           '<rect x="18" y="80" width="56" height="36" rx="4" fill="#FFFFFF"/><path d="M74 88 L88 88 L96 100 L96 116 L74 116 Z" fill="#FFFFFF"/>'
           '<path d="M77 91 L87 91 L92 100 L77 100 Z" fill="#4A5A70"/>'
           f'<rect x="22" y="92" width="48" height="11" rx="2" fill="{o}"/>'
           '<text x="46" y="99.6" font-family="Inter" font-weight="800" font-size="4.3" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.1">BLUEBELL LINEN</text>'
           '<circle cx="32" cy="117" r="6" fill="#22262C"/><circle cx="32" cy="117" r="2.4" fill="#9AA0A6"/><circle cx="86" cy="117" r="6" fill="#22262C"/><circle cx="86" cy="117" r="2.4" fill="#9AA0A6"/>'
           # roll cage with folded linen
           '<rect x="98" y="88" width="16" height="32" fill="none" stroke="#6F7782" stroke-width="1.4"/>'
           + ''.join(f'<rect x="99.5" y="{y}" width="13" height="4.4" rx="1" fill="{col}"/>' for y, col in ((90, "#FFFFFF"), (95, "#F4F1E8"), (100, "#FFFFFF"), (105, "#E3EAF6"), (110, "#FFFFFF"), (115, "#F4F1E8")))
           + '</g><path d="M62 22 L62 142" stroke="#E9ECF1" stroke-width="4"/>'
           '<rect x="2" y="146" width="120" height="7" rx="2" fill="#AEB6C4"/>')
    # sign (top centre)
    sign = (f'<rect x="146" y="22" width="148" height="54" rx="8" fill="#FFFFFF" stroke="{o}" stroke-width="2.5"/>'
            + _bluebell(156, 66, 1.35, o)
            + f'<text x="234" y="47" font-family="Inter" font-weight="800" font-size="12.5" fill="{o}" text-anchor="middle" letter-spacing="0.6">BLUEBELL</text>'
            f'<text x="234" y="57" font-family="Inter" font-weight="800" font-size="6.2" fill="{o}" text-anchor="middle" letter-spacing="2.2">LINEN</text>'
            f'<text x="234" y="69" font-family="Inter" font-weight="700" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="1.2">OPERATIONS</text>')
    # wall screen (right) with the workbook open: grid, highlighted formula cell, tab strip
    sx, sy, sw, sh = 326, 18, 110, 150
    scr = (f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="5" fill="#2B3140"/>'
           f'<rect x="{sx+5}" y="{sy+5}" width="{sw-10}" height="{sh-12}" fill="#FFFFFF"/>'
           f'<rect x="{sx+5}" y="{sy+5}" width="{sw-10}" height="12" fill="#2F7D4F"/>'
           f'<text x="{sx+10}" y="{sy+13.4}" font-family="Inter" font-weight="800" font-size="5.2" fill="#FFFFFF">DELIVERIES · NOV</text>'
           f'<rect x="{sx+5}" y="{sy+17}" width="{sw-10}" height="9" fill="#F1F3F5"/>'
           f'<text x="{sx+9}" y="{sy+23.4}" font-family="Inter" font-weight="700" font-style="italic" font-size="4.4" fill="#5A6270">fx</text>'
           f'<text x="{sx+18}" y="{sy+23.4}" font-family="Inter" font-weight="600" font-size="4.2" fill="#2B3140">=IF(C2-D2&gt;1,"Late","On time")</text>')
    gx0, gy0, cw, rh = sx + 5, sy + 26, 18.8, 9
    cols = ["", "A", "B", "C", "D", "E"]
    for i, col in enumerate(cols):
        x = gx0 + (8 if i else 0) + max(0, i - 1) * cw
        w = 8 if i == 0 else cw
        scr += f'<rect x="{x}" y="{gy0}" width="{w}" height="7" fill="#E4E7EB" stroke="#C9CED6" stroke-width="0.4"/>'
        if col: scr += f'<text x="{x + w/2}" y="{gy0 + 5.2}" font-family="Inter" font-weight="700" font-size="4.2" fill="#5A6270" text-anchor="middle">{col}</text>'
    for r in range(10):
        y = gy0 + 7 + r * rh
        scr += f'<rect x="{gx0}" y="{y}" width="8" height="{rh}" fill="#E4E7EB" stroke="#C9CED6" stroke-width="0.4"/><text x="{gx0+4}" y="{y+6.2}" font-family="Inter" font-weight="600" font-size="3.8" fill="#5A6270" text-anchor="middle">{r+1}</text>'
        for k in range(5):
            x = gx0 + 8 + k * cw
            fill = "#FFFFFF"
            if r == 0: fill = "#EEF1FA"
            scr += f'<rect x="{x}" y="{y}" width="{cw}" height="{rh}" fill="{fill}" stroke="#DCE0E6" stroke-width="0.4"/>'
            if r == 0:
                scr += f'<rect x="{x+3}" y="{y+3.5}" width="{cw-8}" height="2" rx="1" fill="#5A6270"/>'
            elif k < 4:
                scr += f'<rect x="{x+3}" y="{y+3.5}" width="{8 + ((r*3 + k*5) % 4) * 2}" height="1.8" rx="0.9" fill="#9AA3B0"/>'
            else:
                late = r in (3, 7)
                scr += (f'<rect x="{x+2}" y="{y+2}" width="{cw-4}" height="{rh-4}" rx="1.5" fill="{"#FCE2DE" if late else "#DFF2E5"}"/>'
                        f'<text x="{x + cw/2}" y="{y+6}" font-family="Inter" font-weight="700" font-size="3.4" fill="{"#B3402E" if late else "#2F7D4F"}" text-anchor="middle">{"Late" if late else "On time"}</text>')
    # selected cell outline
    scr += f'<rect x="{gx0 + 8 + 4*cw}" y="{gy0 + 7 + 1*rh}" width="{cw}" height="{rh}" fill="none" stroke="#2F7D4F" stroke-width="1.4"/>'
    # tab strip
    ty = sy + sh - 17
    scr += f'<rect x="{sx+5}" y="{ty}" width="{sw-10}" height="10" fill="#F1F3F5"/>'
    tx = sx + 7
    for i, t in enumerate(("Formula", "Import", "Pivot", "Chart", "Checks")):
        w = 3 + len(t) * 2.45
        act = t == "Checks"
        scr += (f'<rect x="{tx:.1f}" y="{ty+1}" width="{w:.1f}" height="8" rx="1" fill="{"#FFFFFF" if act else "#E1E5EA"}" stroke="{"#2F7D4F" if act else "none"}" stroke-width="0.7"/>'
                f'<text x="{tx + w/2:.1f}" y="{ty+6.4}" font-family="Inter" font-weight="{800 if act else 600}" font-size="3.3" fill="{"#2F7D4F" if act else "#5A6270"}" text-anchor="middle">{t}</text>')
        tx += w + 1.4
    # sticky note on the screen bezel
    scr += ('<g transform="rotate(4 404 182)"><rect x="384" y="166" width="42" height="34" fill="#FFE27A"/>'
            '<rect x="384" y="166" width="42" height="5" fill="#F2CE4E"/>'
            '<text x="405" y="180" font-family="Inter" font-weight="800" font-size="4.8" fill="#4A3A10" text-anchor="middle">CHECK</text>'
            '<text x="405" y="187" font-family="Inter" font-weight="800" font-size="4.8" fill="#4A3A10" text-anchor="middle">EVERY</text>'
            '<text x="405" y="194" font-family="Inter" font-weight="800" font-size="4.8" fill="#4A3A10" text-anchor="middle">NUMBER</text></g>')
    # shelf with month binders (left, under the window)
    shelf = '<rect x="6" y="196" width="104" height="5" rx="1.5" fill="#A88A64"/>'
    for i, (m, col) in enumerate(zip(("JUL", "AUG", "SEP", "OCT", "NOV"), ("#5B6FB8", "#2F7D4F", "#F2A93B", "#C2564A", "#5B6FB8"))):
        x = 12 + i * 19
        shelf += (f'<rect x="{x}" y="{160 + (i % 2) * 2}" width="16" height="{36 - (i % 2) * 2}" rx="1.5" fill="{col}"/>'
                  f'<rect x="{x+3}" y="{168 + (i % 2) * 2}" width="10" height="8" rx="1" fill="#FFFFFF"/>'
                  f'<text x="{x+8}" y="{174 + (i % 2) * 2}" font-family="Inter" font-weight="800" font-size="3.8" fill="#2B3140" text-anchor="middle">{m}</text>'
                  f'<circle cx="{x+8}" cy="188" r="2" fill="none" stroke="#FFFFFF" stroke-width="0.9"/>')
    shelf += '<rect x="108" y="200" width="3" height="10" fill="#8E7250"/><rect x="5" y="200" width="3" height="10" fill="#8E7250"/>'
    # desk
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#D9C3A2"/>'
            f'<rect x="0" y="282" width="{PW}" height="8" fill="#C4AB86"/><rect x="0" y="290" width="{PW}" height="3" fill="#A88E6A"/>')
    # laptop (left) with a simple honest bar chart
    lap = ('<rect x="18" y="214" width="84" height="58" rx="4" fill="#2B3140"/><rect x="22" y="218" width="76" height="50" rx="2" fill="#FFFFFF"/>'
           '<text x="26" y="226" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3140">LATE BY ROUTE</text>'
           '<path d="M28 262 L94 262 M28 230 L28 262" stroke="#9AA3B0" stroke-width="0.8"/>')
    for i, hgt in enumerate((14, 24, 9, 18)):
        lap += f'<rect x="{34 + i * 15}" y="{262 - hgt}" width="10" height="{hgt}" fill="{o if i != 1 else a}"/>'
    lap += '<path d="M12 272 L108 272 L114 282 L6 282 Z" fill="#9AA3B0"/><rect x="48" y="275" width="24" height="3" rx="1.5" fill="#7D8694"/>'
    # folded towels with a bluebell tag, mug, calculator (right)
    right = ('<rect x="330" y="262" width="44" height="10" rx="3" fill="#FFFFFF" stroke="#E1DED6" stroke-width="0.8"/>'
             '<rect x="332" y="252" width="40" height="10" rx="3" fill="#F4F1E8" stroke="#E1DED6" stroke-width="0.8"/>'
             '<rect x="334" y="242" width="36" height="10" rx="3" fill="#E3EAF6" stroke="#CFD8E8" stroke-width="0.8"/>'
             '<rect x="330" y="272" width="44" height="10" rx="3" fill="#FFFFFF" stroke="#E1DED6" stroke-width="0.8"/>'
             f'<rect x="364" y="254" width="9" height="12" rx="1" fill="{o}"/><circle cx="368.5" cy="257" r="1" fill="#FFFFFF"/>'
             # calculator
             '<g transform="rotate(-8 404 268)"><rect x="388" y="248" width="32" height="40" rx="4" fill="#3A4150"/><rect x="392" y="252" width="24" height="8" rx="1" fill="#C9E4C9"/>'
             '<text x="414" y="258.6" font-family="Inter" font-weight="700" font-size="5" fill="#2B3140" text-anchor="end">1,248</text>'
             + ''.join(f'<rect x="{392 + (k % 4) * 6.2:.1f}" y="{263 + (k // 4) * 5.6:.1f}" width="4.6" height="4" rx="1" fill="{a if k == 15 else "#8E96A6"}"/>' for k in range(16))
             + '</g>'
             # mug with a bluebell
             f'<rect x="300" y="262" width="20" height="20" rx="3" fill="#FFFFFF" stroke="#D9DDE4" stroke-width="0.8"/><path d="M320 266 Q328 272 320 278" stroke="#FFFFFF" stroke-width="3.4" fill="none"/>'
             + _bluebell(305, 279, 0.5, o))
    return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{shelf}{sign}{scr}{desk}{lap}{right}'''

def _cable_jumper(c):
    o = c["outfit"]; sh = c["outfit_shade"]; col = c["collar"]; cs = c["collar_shade"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    cables = ''
    for cx in (150, 220, 290):
        for k in range(8):
            y = 494 + k * 20
            cables += (f'<path d="M{cx-9} {y} C{cx-9} {y+8} {cx+9} {y+10} {cx+9} {y+18}" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                       f'<path d="M{cx+9} {y} C{cx+9} {y+6} {cx+3} {y+8} {cx+1} {y+9}" stroke="{sh}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        cables += f'<path d="M{cx-22} 486 L{cx-22} 640 M{cx+22} 486 L{cx+22} 640" stroke="{sh}" stroke-width="2" opacity="0.7"/>'
    return f"""
    <defs><clipPath id="cjT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#cjT)">{cables}
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L104 640 Z M406 640 L406 566 C402 522 374 494 342 482 L336 640 Z" fill="{sh}" opacity="0.55"/>
    </g>
    <path d="M168 446 Q220 498 272 446" stroke="{sh}" stroke-width="16" fill="none" stroke-linecap="round"/>
    <path d="M168 446 Q220 498 272 446" stroke="{o}" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="2 4" opacity="0.6"/>
    <path d="M182 444 Q220 486 258 444 Z" fill="{c["skin_shade"]}"/>
    <path d="M182 444 L170 470 L214 476 L220 470 Z" fill="{col}" stroke="{cs}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M258 444 L270 470 L226 476 L220 470 Z" fill="{col}" stroke="{cs}" stroke-width="2" stroke-linejoin="round"/>
    <circle cx="220" cy="478" r="3" fill="{cs}"/>
    <g transform="translate(300 524)">{_bluebell(0, 0, 1.1, "#FFFFFF")}</g>
    <circle cx="302" cy="526" r="2.2" fill="{a}"/>"""

def _clip_lob(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]; a = c["accent"]
    # side-parted, collarbone-length lob; left side tucked behind the ear with two bright clips
    top = (f'<path d="M124 292 C112 196 166 144 232 142 C300 142 338 200 318 300 C312 262 300 232 280 214 C252 210 224 200 196 182 C176 210 150 228 136 252 C130 266 126 280 124 292 Z" fill="{h}"/>'
           f'<path d="M196 182 C226 206 262 214 290 222 C302 238 312 262 316 300" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.5"/>'
           f'<path d="M170 168 C196 152 236 148 270 160" stroke="{hl}" stroke-width="6" fill="none" opacity="0.55" stroke-linecap="round"/>'
           f'<path d="M206 156 C230 150 262 156 286 176" stroke="{hl}" stroke-width="3" fill="none" opacity="0.5" stroke-linecap="round"/>')
    # right side falls past the cheek
    right = (f'<path d="M300 220 C326 250 334 300 330 352 C328 380 316 400 300 404 C312 380 314 350 310 320 C306 284 300 252 290 230 Z" fill="{h}"/>'
             f'<path d="M318 290 C322 320 322 350 312 380" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>')
    clips = (f'<rect x="132" y="236" width="26" height="6" rx="3" fill="{a}" transform="rotate(-38 145 239)"/>'
             f'<rect x="128" y="250" width="26" height="6" rx="3" fill="#5B6FB8" transform="rotate(-38 141 253)"/>')
    return top + right + clips

def _clip_lob_back(c):
    h = c["hair"]; hd = c["hair_dark"]
    return (f'<path d="M122 280 C112 330 116 380 132 412 C150 420 168 410 170 396 C152 360 146 320 150 280 Z" fill="{hd}"/>'
            f'<path d="M318 280 C330 330 330 390 312 418 C296 424 284 416 284 404 C300 370 306 330 300 280 Z" fill="{h}"/>')

def _wren(x, y, k=1.0, col="#7A4E2D"):
    # small round wren with a cocked tail
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="0" rx="10" ry="7.5" fill="{col}"/><circle cx="8" cy="-5" r="5" fill="{col}"/>'
            f'<path d="M-8 -3 L-15 -14 L-11 -2 Z" fill="{col}"/><path d="M12.5 -5 L17 -4 L12.5 -3 Z" fill="#E8B04B"/>'
            '<circle cx="9.5" cy="-6" r="1.1" fill="#FFFFFF"/><path d="M-3 -2 Q2 3 6 -1" stroke="#FFFFFF" stroke-width="1" fill="none" opacity="0.6"/></g>')

def _cleaning_store(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="250" r="170" fill="#FFFFFF" opacity="0.25"/>'
    tiles = ''.join(f'<rect x="0" y="{y}" width="{PW}" height="1" fill="#9FB8B5" opacity="0.35"/>' for y in range(20, 282, 26))
    # company sign (top centre)
    sign = (f'<rect x="146" y="22" width="148" height="54" rx="8" fill="{o}" stroke="#14494F" stroke-width="2.5"/>'
            '<rect x="151" y="27" width="138" height="44" rx="5" fill="none" stroke="#FFFFFF" stroke-width="0.8" opacity="0.35"/>'
            + _wren(172, 52, 1.0, "#F4EFE6") +
            '<text x="236" y="50" font-family="Inter" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">WRENFIELD</text>'
            f'<text x="236" y="63" font-family="Inter" font-weight="800" font-size="6.2" fill="{a}" text-anchor="middle" letter-spacing="1.6">CLEANING</text>')
    # floor plan of the client's office (left, top) with a dashed route through 7 numbered rooms
    fp = ('<rect x="6" y="14" width="114" height="110" rx="3" fill="#FFFFFF" stroke="#C7D3D2" stroke-width="1.2"/>'
          '<text x="63" y="25" font-family="Inter" font-weight="800" font-size="5.4" fill="#2B3440" text-anchor="middle">FENWICK &amp; ASH · FLOOR PLAN</text>'
          '<rect x="14" y="31" width="98" height="86" fill="#F3F7F7" stroke="#3A4A55" stroke-width="1.6"/>'
          '<path d="M14 66 L52 66 M52 31 L52 117 M52 88 L112 88 M82 31 L82 88 M14 96 L52 96" stroke="#3A4A55" stroke-width="1.2"/>')
    rooms = ((33, 110, "1"), (33, 82, "2"), (67, 60, "3"), (97, 50, "4"), (97, 75, "5"), (82, 104, "6"), (33, 48, "7"))
    fp += '<path d="M' + ' L'.join(f'{x} {y}' for x, y, _ in rooms) + f'" stroke="{a}" stroke-width="1.6" fill="none" stroke-dasharray="3 2.5"/>'
    fp += ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{o if n != "4" else a}"/><text x="{x}" y="{y+2}" font-family="Inter" font-weight="800" font-size="5.6" fill="#FFFFFF" text-anchor="middle">{n}</text>' for x, y, n in rooms)
    # colour-coded cloths on hooks (left, under plan)
    cloths = '<rect x="10" y="134" width="106" height="4" rx="2" fill="#8A9AA0"/>'
    for i, col in enumerate(("#D9483B", "#F2C230", "#3B78C9", "#3E9A5A")):
        x = 16 + i * 25
        cloths += (f'<circle cx="{x+9}" cy="138" r="2" fill="#5D6872"/>'
                   f'<path d="M{x} 140 L{x+18} 140 L{x+20} 170 Q{x+9} 176 {x-2} 170 Z" fill="{col}"/>'
                   + ''.join(f'<path d="M{x+1} {y} L{x+18} {y}" stroke="#FFFFFF" stroke-width="0.6" opacity="0.35"/>' for y in range(146, 170, 5)))
    # SDS folder shelf (left, lower)
    sds = ('<rect x="8" y="216" width="108" height="5" rx="1.5" fill="#8A9AA0"/>'
           '<rect x="14" y="182" width="22" height="34" rx="2" fill="#F2C230"/><rect x="18" y="188" width="14" height="10" rx="1" fill="#FFFFFF"/>'
           '<text x="25" y="195" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">SDS</text>'
           '<rect x="38" y="184" width="18" height="32" rx="2" fill="#3A4A55"/><rect x="41" y="190" width="12" height="8" rx="1" fill="#FFFFFF"/>'
           '<text x="47" y="196" font-family="Inter" font-weight="800" font-size="3.4" fill="#2B3440" text-anchor="middle">COSHH</text>')
    # generic labelled bottles (no brands)
    for i, (col, lab) in enumerate((("#7CC6E8", "GLASS"), ("#F4A6B8", "WASH-\nROOM"), ("#9ED88A", "FLOOR"))):
        x = 62 + i * 18
        sds += (f'<rect x="{x}" y="192" width="14" height="24" rx="3" fill="{col}"/><rect x="{x+4}" y="184" width="6" height="9" fill="#FFFFFF"/>'
                f'<path d="M{x+10} 186 L{x+15} 186 L{x+15} 189" stroke="#FFFFFF" stroke-width="2" fill="none"/>'
                f'<rect x="{x+2}" y="200" width="10" height="9" rx="1" fill="#FFFFFF"/>'
                f'<path d="M{x+7} 202 L{x+10} 207 L{x+4} 207 Z" fill="none" stroke="#D9483B" stroke-width="0.8"/>')
    # rota whiteboard (right)
    rota = ('<rect x="324" y="14" width="110" height="124" rx="3" fill="#FFFFFF" stroke="#9AA6AF" stroke-width="2"/>'
            f'<rect x="324" y="14" width="110" height="14" rx="3" fill="{o}"/>'
            '<text x="379" y="24" font-family="Inter" font-weight="800" font-size="6.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">ROTA · THIS WEEK</text>')
    names = ("GRACE", "ANA", "DEE", "SAM")
    for j, d in enumerate("MTWTF"):
        rota += f'<text x="{364 + j * 14}" y="38" font-family="Inter" font-weight="800" font-size="5" fill="#5D6872" text-anchor="middle">{d}</text>'
    for i, n in enumerate(names):
        y = 46 + i * 20
        rota += f'<text x="330" y="{y+8}" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440">{n}</text>'
        for j in range(5):
            on = (i + j) % 3 != 2
            col = "#3E9A5A" if on else "#E6ECEF"
            if i == 2 and j == 3: col = a
            rota += f'<rect x="{358 + j * 14}" y="{y}" width="12" height="12" rx="2" fill="{col}"/>'
    rota += (f'<text x="379" y="132" font-family="Inter" font-weight="700" font-size="4.8" fill="{a}" text-anchor="middle">DEE OFF THU · COVER?</text>')
    # yellow wet-floor sign + mop bucket (right, lower)
    floor = ('<path d="M352 278 L368 168 L384 278 Z" fill="#F2C230" stroke="#C99A12" stroke-width="2" stroke-linejoin="round"/>'
             '<path d="M368 196 L378 214 L358 214 Z" fill="none" stroke="#2B3440" stroke-width="1.6"/><text x="368" y="212" font-family="Inter" font-weight="800" font-size="8" fill="#2B3440" text-anchor="middle">!</text>'
             '<text x="368" y="232" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle">WET</text>'
             '<text x="368" y="240" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle">FLOOR</text>'
             '<path d="M402 150 L414 270" stroke="#9AA6AF" stroke-width="4" stroke-linecap="round"/>'
             '<path d="M392 236 L436 236 L430 280 L398 280 Z" fill="#3B78C9"/><path d="M392 236 L436 236" stroke="#2A5C9E" stroke-width="3"/>'
             '<path d="M398 236 Q414 222 430 236" stroke="#5D6872" stroke-width="1.6" fill="none"/>'
             '<rect x="394" y="166" width="38" height="56" rx="2" fill="#F4EFE6" stroke="#C9C1B2" stroke-width="1"/>'
             f'<rect x="394" y="166" width="38" height="9" fill="{a}"/><text x="413" y="172.6" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" text-anchor="middle">CHECKS</text>'
             + ''.join(f'<path d="M398 {182+k*9} l2 2 l4 -4" stroke="#3E9A5A" stroke-width="1.2" fill="none"/><rect x="406" y="{181+k*9}" width="22" height="1.6" fill="#B0B6BC"/>' for k in range(4)))
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#C9D6D4"/>'
            f'<rect x="0" y="282" width="{PW}" height="8" fill="#AFC1BE"/><rect x="0" y="290" width="{PW}" height="3" fill="#8FA4A1"/>')
    # tablet with an open-plan checklist (left on desk)
    tab = ('<rect x="14" y="228" width="92" height="54" rx="5" fill="#2B3140"/><rect x="18" y="232" width="84" height="46" rx="2" fill="#FFFFFF"/>'
           f'<rect x="18" y="232" width="84" height="8" fill="{o}"/><text x="22" y="238" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF">3 · OPEN PLAN · DAILY</text>'
           + ''.join(f'<rect x="22" y="{244+k*8}" width="5" height="5" rx="1" fill="{"#3E9A5A" if k < 3 else "#FFFFFF"}" stroke="#3E9A5A" stroke-width="0.8"/><rect x="30" y="{246+k*8}" width="{50 - k*6}" height="1.8" fill="#B0B6BC"/>' for k in range(4)))
    # spray bottle + caddy, mug (right of centre on desk)
    caddy = ('<path d="M300 262 L344 262 L340 282 L304 282 Z" fill="#3B78C9"/><path d="M308 262 Q322 246 336 262" stroke="#2A5C9E" stroke-width="3" fill="none"/>'
             '<rect x="306" y="244" width="10" height="20" rx="2" fill="#7CC6E8"/><rect x="308" y="238" width="6" height="7" fill="#FFFFFF"/>'
             '<rect x="328" y="248" width="10" height="16" rx="2" fill="#D9483B"/>')
    mug = (f'<rect x="270" y="264" width="18" height="18" rx="3" fill="{a}"/><path d="M288 268 Q295 273 288 278" stroke="{a}" stroke-width="3" fill="none"/>'
           + _wren(279, 274, 0.42, "#FFFFFF"))
    return f'''<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{tiles}{glow}{fp}{cloths}{sds}{sign}{rota}{floor}{desk}{tab}{caddy}{mug}'''

def _cleaning_tabard(c):
    o = c["outfit"]; sh = c["outfit_shade"]; t = c["tee"]; ts = c["tee_shade"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="ctT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{t}"/>
    <g clip-path="url(#ctT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{ts}"/>
      <path d="M122 640 L118 500 C130 476 152 458 172 448 Q220 520 268 448 C288 458 310 476 322 500 L318 640 Z" fill="{o}"/>
      <path d="M122 640 L118 500 C124 488 130 480 138 472 L144 640 Z M318 640 L322 500 C316 488 310 480 302 472 L296 640 Z" fill="{sh}"/>
      <path d="M172 448 Q220 520 268 448" stroke="{a}" stroke-width="5" fill="none"/>
      <path d="M150 570 L290 570" stroke="{sh}" stroke-width="2" stroke-dasharray="5 4"/>
      <rect x="236" y="578" width="62" height="50" rx="4" fill="{sh}"/><path d="M236 590 L298 590" stroke="{o}" stroke-width="1.5"/>
      <path d="M246 578 L250 556 L262 554 L264 578 Z" fill="#F2C230"/><path d="M252 562 l8 0 M252 568 l9 0" stroke="#D9A920" stroke-width="1"/>
      <rect x="276" y="566" width="5" height="14" rx="1" fill="{a}"/>
    </g>
    <path d="M182 444 Q220 486 258 444 Z" fill="{c["skin_shade"]}"/>
    <path d="M176 446 Q220 492 264 446" stroke="{ts}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <g transform="translate(176 534)">{_wren(0, 0, 1.15, "#FFFFFF")}</g>
    <text x="176" y="556" font-family="Inter" font-weight="800" font-size="7" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">WRENFIELD</text>
    <rect x="236" y="516" width="54" height="26" rx="4" fill="#FFFFFF"/><rect x="236" y="516" width="54" height="7" rx="3" fill="{a}"/>
    <text x="263" y="533" font-family="Inter" font-weight="800" font-size="8" fill="#2B3440" text-anchor="middle">GRACE</text>
    <text x="263" y="540" font-family="Inter" font-weight="700" font-size="4.6" fill="#5D6872" text-anchor="middle">OWNER</text>"""

def _half_up_bun(c):
    h = c["hair"]; hl = c["hair_light"]; a = c["accent"]
    # centre-parted top swept back into a half-up bun; loose lengths frame the face
    top = (f'<path d="M124 296 C110 200 162 150 220 148 C278 150 330 200 316 296 C310 262 300 236 284 220 C262 206 236 196 220 182 C204 196 178 206 156 220 C140 236 130 262 124 296 Z" fill="{h}"/>'
           f'<path d="M220 150 L220 184" stroke="{c["skin_shade"]}" stroke-width="2" opacity="0.7"/>'
           f'<path d="M168 176 C186 162 204 156 218 156 M222 156 C238 156 256 162 274 176" stroke="{hl}" stroke-width="4" fill="none" opacity="0.7" stroke-linecap="round"/>'
           f'<path d="M150 210 C170 190 196 178 214 176 M226 176 C246 178 270 190 290 210" stroke="{hl}" stroke-width="2.4" fill="none" opacity="0.55" stroke-linecap="round"/>')
    sides = (f'<path d="M128 250 C116 300 118 352 128 392 C136 404 148 404 150 396 C140 360 138 320 144 276 Z" fill="{h}"/>'
             f'<path d="M312 250 C324 300 322 352 312 392 C304 404 292 404 290 396 C300 360 302 320 296 276 Z" fill="{h}"/>'
             f'<path d="M132 300 C130 330 132 360 138 384 M308 300 C310 330 308 360 302 384" stroke="{hl}" stroke-width="2.2" fill="none" opacity="0.6" stroke-linecap="round"/>')
    band = (f'<ellipse cx="220" cy="156" rx="24" ry="8" fill="{a}"/>'
            f'<path d="M200 156 q5 4 10 0 q5 4 10 0 q5 4 10 0 q5 4 10 0" stroke="#FFFFFF" stroke-width="1.4" fill="none" opacity="0.55"/>')
    return top + sides + band

def _half_up_bun_back(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]; a = c["accent"]
    return (f'<path d="M120 270 C104 340 108 420 126 452 C150 462 176 450 176 430 L264 430 C264 450 290 462 314 452 C332 420 336 340 320 270 Z" fill="{hd}"/>'
            f'<circle cx="220" cy="134" r="30" fill="{h}"/>'
            f'<path d="M198 124 C210 110 232 108 244 122 M196 140 C212 128 232 128 246 142" stroke="{hl}" stroke-width="3" fill="none" opacity="0.6" stroke-linecap="round"/>'
            '')


def _kittiwake(x, y, k=1.0, col="#FFFFFF", beak="#F2C230"):
    """Small gull-like seabird in flight (kittiwake), centred at x, y."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-16 -2 Q-8 -10 0 -1 Q8 -10 16 -2 Q8 -5 0 3 Q-8 -5 -16 -2 Z" fill="{col}"/>'
            f'<path d="M-16 -2 L-13 -4 L-12 -1 Z M16 -2 L13 -4 L12 -1 Z" fill="#1E2430"/>'
            f'<circle cx="0" cy="1" r="2.6" fill="{col}"/><path d="M2 1 L5.5 2 L2 2.8 Z" fill="{beak}"/></g>')

def _it_service_desk(c):
    a = c["accent"]; o = c["outfit"]; s = c["sea"]
    glow = '<circle cx="220" cy="250" r="170" fill="#FFFFFF" opacity="0.28"/>'
    panels = ''.join(f'<rect x="{x}" y="0" width="1.2" height="282" fill="#9FB0C2" opacity="0.35"/>' for x in range(0, PW, 55))
    # sign (top centre)
    sign = (f'<rect x="142" y="20" width="156" height="56" rx="8" fill="{s}" stroke="#1D4C6E" stroke-width="2.5"/>'
            + _kittiwake(166, 46, 1.05, "#FFFFFF", a) +
            '<text x="238" y="46" font-family="Inter" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">KITTIWAKE</text>'
            f'<text x="238" y="60" font-family="Inter" font-weight="800" font-size="6" fill="{a}" text-anchor="middle" letter-spacing="1.4">IT SERVICE DESK</text>')
    # wall screen with today's ticket queue (left)
    q = ('<rect x="6" y="14" width="120" height="104" rx="4" fill="#1A2030" stroke="#0E121C" stroke-width="3"/>'
         f'<rect x="10" y="18" width="112" height="12" fill="{s}"/>'
         '<text x="15" y="26.5" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" letter-spacing="0.6">QUEUE · TODAY</text>')
    rows = (("P2", "#F2994A", "PRINTER · FLOOR 2"), ("P3", "#5BA8E0", "NEW STARTER KIT"), ("P1", "#E5534B", "LINE 3 SCANNERS"),
            ("P3", "#5BA8E0", "SHARED DRIVE"), ("P4", "#7BC67E", "MONITOR REQUEST"))
    for i, (p, col, t) in enumerate(rows):
        y = 36 + i * 15
        hl = '<rect x="10" y="{0}" width="112" height="13" fill="#FFFFFF" opacity="0.08"/>'.format(y - 2) if i == 0 else ''
        q += (hl + f'<rect x="14" y="{y}" width="14" height="9" rx="2" fill="{col}"/>'
              f'<text x="21" y="{y+6.6}" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle">{p}</text>'
              f'<text x="33" y="{y+6.6}" font-family="Inter" font-weight="700" font-size="5.4" fill="#DDE5EE">{t}</text>')
    # shelf with loaner laptops and a cable box (left, lower)
    shelf = '<rect x="6" y="214" width="120" height="5" rx="1.5" fill="#7D8A99"/>'
    for i in range(3):
        y = 186 + i * 9
        shelf += (f'<rect x="12" y="{y}" width="58" height="7" rx="2" fill="#5D6672"/><rect x="12" y="{y}" width="58" height="2" fill="#7D8794"/>'
                  f'<rect x="54" y="{y+2.5}" width="12" height="3.5" rx="0.6" fill="#FFFFFF"/>'
                  f'<text x="60" y="{y+5.4}" font-family="Inter" font-weight="800" font-size="2.8" fill="#2B3440" text-anchor="middle">LOAN {i+1}</text>')
    shelf += ('<rect x="78" y="176" width="42" height="38" rx="2" fill="#C9A878"/><rect x="78" y="176" width="42" height="8" fill="#B8956A"/>'
              '<rect x="85" y="190" width="28" height="11" rx="1" fill="#FFFFFF"/>'
              '<text x="99" y="197.8" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">CABLES</text>'
              '<path d="M92 176 C88 166 100 162 98 172 C96 180 108 168 106 176" stroke="#2B3440" stroke-width="2" fill="none"/>')
    # whiteboard with known issues + sticky notes (right)
    wb = ('<rect x="318" y="14" width="116" height="118" rx="3" fill="#FFFFFF" stroke="#9AA6AF" stroke-width="2"/>'
          f'<rect x="318" y="14" width="116" height="14" rx="3" fill="{o}"/>'
          '<text x="376" y="24" font-family="Inter" font-weight="800" font-size="6.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">KNOWN ISSUES</text>'
          '<circle cx="328" cy="40" r="3.5" fill="#E5534B"/><text x="336" y="42" font-family="Inter" font-weight="700" font-size="5.6" fill="#2B3440">VPN slow · aware</text>'
          '<text x="336" y="51" font-family="Inter" font-weight="600" font-size="4.6" fill="#5D6872">next update 11:00</text>'
          '<circle cx="328" cy="62" r="3.5" fill="#F2994A"/><text x="336" y="64" font-family="Inter" font-weight="700" font-size="5.6" fill="#2B3440">Printer F2 · fix in test</text>'
          '<circle cx="328" cy="78" r="3.5" fill="#7BC67E"/><text x="336" y="80" font-family="Inter" font-weight="700" font-size="5.6" fill="#2B3440">Wi-Fi canteen · fixed</text>'
          '<path d="M326 90 L426 90" stroke="#D6DCE2" stroke-width="1"/>'
          f'<rect x="326" y="96" width="46" height="30" fill="{a}" transform="rotate(-3 349 111)"/>'
          '<text x="349" y="108" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(-3 349 111)">WE NEVER ASK</text>'
          '<text x="349" y="115" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(-3 349 111)">FOR PASSWORDS</text>'
          '<rect x="380" y="98" width="46" height="28" fill="#9ED3F0" transform="rotate(2 403 112)"/>'
          '<text x="403" y="110" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(2 403 112)">TEST FIRST</text>'
          '<text x="403" y="117" font-family="Inter" font-weight="700" font-size="4" fill="#2B3440" text-anchor="middle" transform="rotate(2 403 112)">-WhatIf</text>')
    # network cabinet (right, lower)
    rack = ('<rect x="370" y="150" width="62" height="132" rx="3" fill="#2B303A"/><rect x="375" y="156" width="52" height="120" rx="2" fill="#1C2028"/>')
    for i in range(6):
        y = 160 + i * 19
        rack += f'<rect x="378" y="{y}" width="46" height="13" rx="1.5" fill="#3A404C"/>'
        rack += ''.join(f'<circle cx="{383 + k*5}" cy="{y+6.5}" r="1.3" fill="{("#7BC67E", "#7BC67E", "#F2C230", "#7BC67E", "#5BA8E0")[(i+k) % 5]}"/>' for k in range(5) if (i + k) % 3)
        rack += f'<rect x="408" y="{y+4}" width="12" height="5" rx="1" fill="#555C68"/>'
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#C5CDD6"/>'
            f'<rect x="0" y="282" width="{PW}" height="8" fill="#AAB5C1"/><rect x="0" y="290" width="{PW}" height="3" fill="#8D99A6"/>')
    # laptop on desk with a script window showing -WhatIf (left)
    lap = ('<path d="M10 282 L118 282 L112 276 L16 276 Z" fill="#8A929C"/>'
           '<rect x="20" y="222" width="88" height="54" rx="3" fill="#2B303A"/><rect x="24" y="226" width="80" height="46" rx="1.5" fill="#12243A"/>'
           '<text x="27" y="234" font-family="monospace" font-weight="700" font-size="5" fill="#7BC67E">PS&gt;</text>'
           '<rect x="44" y="230" width="34" height="3.4" rx="1" fill="#9ED3F0"/>'
           f'<text x="27" y="243" font-family="monospace" font-weight="700" font-size="5" fill="{a}">-WhatIf</text>'
           '<rect x="27" y="249" width="54" height="3" rx="1" fill="#5D7590"/><rect x="27" y="256" width="40" height="3" rx="1" fill="#5D7590"/>'
           '<rect x="27" y="263" width="30" height="3.4" rx="1" fill="#7BC67E"/>'
           '<text x="96" y="268" font-family="Inter" font-weight="800" font-size="4" fill="#E5534B" text-anchor="end">TEST VM</text>')
    # label printer and mug (right of centre)
    lp = ('<rect x="300" y="262" width="34" height="20" rx="4" fill="#E9ECEF" stroke="#B9C0C8" stroke-width="1"/>'
          '<rect x="306" y="254" width="22" height="10" rx="1" fill="#FFFFFF" stroke="#C9CED6" stroke-width="0.8"/>'
          '<rect x="309" y="257" width="16" height="2" fill="#2B3440"/><circle cx="326" cy="272" r="2.4" fill="#5BA8E0"/>')
    mug = (f'<rect x="336" y="262" width="20" height="20" rx="3" fill="{s}"/><path d="M356 266 Q364 272 356 278" stroke="{s}" stroke-width="3" fill="none"/>'
           + _kittiwake(346, 271, 0.4, "#FFFFFF", a))
    lp = ""
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{panels}{glow}{q}{shelf}{sign}{wb}{rack}{desk}{lap}{lp}{mug}"""

def _sweater_headset(c):
    o = c["outfit"]; sh = c["outfit_shade"]; sr = c["shirt"]; ss = c["shirt_shade"]; a = c["accent"]; s = c["sea"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="shT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#shT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      {''.join(f'<path d="M{x} 470 L{x} 640" stroke="{sh}" stroke-width="1.4" opacity="0.5"/>' for x in range(124, 320, 9))}
      <rect x="34" y="626" width="372" height="14" fill="{sh}"/>
    </g>
    <path d="M178 446 Q220 500 262 446 Z" fill="{sr}"/>
    <path d="M190 448 Q220 488 250 448 Z" fill="{c["skin_shade"]}"/>
    <path d="M176 444 L198 478 L210 462 L190 440 Z M264 444 L242 478 L230 462 L250 440 Z" fill="{sr}" stroke="{ss}" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M172 446 Q220 506 268 446" stroke="{sh}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M196 470 C194 510 202 540 212 562 M244 470 C246 510 238 540 228 562" stroke="{s}" stroke-width="5" fill="none"/>
    <rect x="186" y="558" width="68" height="48" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="186" y="558" width="68" height="11" rx="5" fill="{s}"/><rect x="186" y="564" width="68" height="5" fill="{s}"/>
    <text x="220" y="566" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">KITTIWAKE</text>
    <circle cx="202" cy="584" r="9" fill="{c["skin"]}"/><path d="M193 582 C194 572 210 572 211 582 C206 577 198 577 193 582 Z" fill="{c["hair"]}"/>
    <text x="234" y="584" font-family="Inter" font-weight="800" font-size="7.4" fill="#2B3440" text-anchor="middle">MARCO</text>
    <text x="234" y="593" font-family="Inter" font-weight="700" font-size="4.2" fill="#5D6872" text-anchor="middle">IT SERVICE DESK</text>
    <rect x="192" y="598" width="56" height="3" rx="1.5" fill="{a}"/>
    <path d="M150 470 C150 438 290 438 290 470" stroke="#23262D" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M150 470 C150 446 290 446 290 470" stroke="#4A505C" stroke-width="2" fill="none" opacity="0.7"/>
    <rect x="134" y="462" width="30" height="38" rx="12" fill="#23262D"/><rect x="139" y="467" width="20" height="28" rx="9" fill="#3A3F49"/>
    <rect x="276" y="462" width="30" height="38" rx="12" fill="#23262D"/><rect x="281" y="467" width="20" height="28" rx="9" fill="#3A3F49"/>
    <circle cx="149" cy="481" r="3" fill="{a}"/>
    <path d="M152 498 C160 520 176 528 192 526" stroke="#23262D" stroke-width="4" fill="none" stroke-linecap="round"/>
    <rect x="188" y="521" width="12" height="9" rx="4" fill="#23262D"/>"""

def _swept_fringe_fade(c):
    h = c["hair"]; hl = c["hair_light"]
    # faded sides (lighter, semi-transparent) and a textured top swept across to the viewer's right
    sides = (f'<path d="M126 300 C120 268 124 238 136 218 C146 234 144 266 142 300 Z M314 300 C320 268 316 238 304 218 C294 234 296 266 298 300 Z" fill="{h}" opacity="0.78"/>')
    top = (f'<path d="M128 250 C118 182 162 134 222 132 C286 134 326 178 314 246 C308 226 296 212 282 206 '
           f'C276 222 262 232 246 236 C232 228 220 224 204 226 C186 228 168 236 154 244 C146 236 138 238 128 250 Z" fill="{h}"/>'
           f'<path d="M154 244 C170 220 196 212 214 214 C200 224 184 236 176 252 C168 248 160 246 154 244 Z" fill="{h}"/>')
    strands = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.75"/>' for d in (
        "M162 196 C190 170 232 160 270 172", "M150 222 C176 196 214 186 252 194", "M180 160 C206 146 240 146 268 156",
        "M234 214 C256 206 278 206 296 214", "M168 240 C182 222 200 214 214 214"))
    return sides + top + strands


def _lantern(x, y, k=1.0, col="#F2B84B", frame="#FFFFFF"):
    """Small harbour lantern icon centred at x, y."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-4 -15 Q0 -20 4 -15" stroke="{frame}" stroke-width="1.6" fill="none"/>'
            f'<path d="M-7 -12 L7 -12 L5 -9 L-5 -9 Z" fill="{frame}"/>'
            f'<rect x="-6" y="-9" width="12" height="16" rx="2" fill="{col}" stroke="{frame}" stroke-width="1.6"/>'
            f'<path d="M0 -6 Q3 -1 0 4 Q-3 -1 0 -6 Z" fill="#FFFFFF" opacity="0.85"/>'
            f'<path d="M-7 7 L7 7 L5 10 L-5 10 Z" fill="{frame}"/></g>')

def _ferry(x, y, k=1.0, hull="#22395E", band="#F2B84B"):
    """Simple car ferry silhouette, bow to the right, waterline at y."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-30 -8 L30 -8 L24 0 L-26 0 Z" fill="{hull}"/>'
            f'<rect x="-26" y="-11" width="50" height="3" fill="{band}"/>'
            f'<rect x="-20" y="-19" width="34" height="8" rx="1" fill="#FFFFFF"/>'
            + ''.join(f'<rect x="{-17 + i*6}" y="-17" width="3.5" height="3" fill="{hull}" opacity="0.7"/>' for i in range(5))
            + f'<rect x="-10" y="-25" width="14" height="6" rx="1" fill="#FFFFFF"/><rect x="-2" y="-30" width="4" height="5" fill="{band}"/></g>')

def _presentation_room(c):
    a = c["accent"]; o = c["outfit"]; n = c["navy"]; t = c["hijab"]
    glow = '<circle cx="220" cy="250" r="170" fill="#FFFFFF" opacity="0.3"/>'
    panels = ''.join(f'<rect x="{x}" y="0" width="1.2" height="282" fill="#A9B3C0" opacity="0.3"/>' for x in range(0, PW, 62))
    # sign (top centre)
    sign = (f'<rect x="142" y="18" width="156" height="58" rx="8" fill="{n}" stroke="#162845" stroke-width="2.5"/>'
            + _lantern(168, 47, 1.2, a, "#FFFFFF") +
            '<text x="240" y="45" font-family="Inter" font-weight="800" font-size="11.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.4">LANTERNWICK</text>'
            f'<text x="240" y="59" font-family="Inter" font-weight="800" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="1.2">FERRIES · TRAINING ROOM</text>')
    # pull-down projector screen with the current slide (left)
    scr = ('<rect x="4" y="8" width="128" height="7" rx="3" fill="#59616E"/>'
           '<rect x="8" y="15" width="120" height="112" fill="#FBFBFA" stroke="#C9CED6" stroke-width="1.5"/>'
           '<rect x="64" y="127" width="8" height="5" rx="1" fill="#59616E"/>'
           f'<rect x="14" y="22" width="108" height="16" fill="{n}"/>'
           '<text x="19" y="32.5" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" letter-spacing="0.3">WINTER TIMETABLE</text>'
           f'<text x="19" y="48" font-family="Inter" font-weight="800" font-size="5.4" fill="{n}">What changes for you</text>'
           '<path d="M14 98 Q30 94 46 98 T78 98 T110 98 L122 98 L122 104 L14 104 Z" fill="#9ED3F0"/>'
           + _ferry(84, 97, 0.62, n, a) +
           ''.join(f'<circle cx="19" cy="{58 + i*10}" r="2" fill="{(a, t, o)[i]}"/><rect x="25" y="{56 + i*10}" width="{(44, 36, 40)[i]}" height="4" rx="2" fill="#B9C1CC"/>' for i in range(3))
           + '<text x="118" y="122" font-family="Inter" font-weight="700" font-size="4.6" fill="#8A93A0" text-anchor="end">3 / 10</text>')
    # sticky notes below the screen
    notes = (f'<rect x="12" y="150" width="50" height="34" fill="{a}" transform="rotate(-4 37 167)"/>'
             '<text x="37" y="164" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(-4 37 167)">CHECK EVERY</text>'
             '<text x="37" y="172" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(-4 37 167)">FIGURE</text>'
             '<rect x="68" y="156" width="46" height="32" fill="#BFE3D8" transform="rotate(3 91 172)"/>'
             '<text x="91" y="169" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(3 91 172)">ONE MESSAGE</text>'
             '<text x="91" y="177" font-family="Inter" font-weight="700" font-size="4.2" fill="#2B3440" text-anchor="middle" transform="rotate(3 91 172)">10 MINUTES</text>')
    # countdown calendar (right)
    cal = ('<rect x="320" y="14" width="114" height="104" rx="4" fill="#FFFFFF" stroke="#AEB7C2" stroke-width="2"/>'
           f'<rect x="320" y="14" width="114" height="16" rx="4" fill="{o}"/><rect x="320" y="24" width="114" height="6" fill="{o}"/>'
           '<text x="377" y="25" font-family="Inter" font-weight="800" font-size="6.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">ALL-STAFF TALK</text>'
           '<text x="377" y="40" font-family="Inter" font-weight="700" font-size="4.6" fill="#5D6872" text-anchor="middle" letter-spacing="0.6">DAYS TO GO</text>')
    labels = ["7", "6", "5", "4", "3", "2", "TALK", "+1"]
    for i, lab in enumerate(labels):
        col, row = i % 4, i // 4
        x = 326 + col * 26; y = 46 + row * 32
        fill = a if lab == "TALK" else "#F3F5F8"
        cal += (f'<rect x="{x}" y="{y}" width="22" height="26" rx="2" fill="{fill}" stroke="#C9D0D8" stroke-width="1"/>'
                f'<text x="{x+11}" y="{y+16.5}" font-family="Inter" font-weight="800" font-size="{6 if len(lab) > 2 else 9}" fill="#2B3440" text-anchor="middle">{lab}</text>')
        if i < 3:
            cal += f'<path d="M{x+3} {y+3} L{x+19} {y+23} M{x+19} {y+3} L{x+3} {y+23}" stroke="#E5534B" stroke-width="2" stroke-linecap="round"/>'
    # window onto the harbour with a ferry (right, lower)
    win = ('<rect x="358" y="134" width="78" height="122" rx="3" fill="#F4F6F8"/>'
           '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFDDF0"/><stop offset="1" stop-color="#E9F3F9"/></linearGradient></defs>'
           '<rect x="363" y="139" width="68" height="112" fill="url(#sky)"/>'
           '<path d="M363 214 L380 200 L396 210 L414 196 L431 206 L431 222 L363 222 Z" fill="#8FB59A"/>'
           '<rect x="363" y="220" width="68" height="31" fill="#5B97BF"/>'
           '<path d="M367 238 L383 238 M392 246 L410 246" stroke="#FFFFFF" stroke-width="1.4" opacity="0.6" stroke-linecap="round"/>'
           + _ferry(400, 232, 0.5, n, a) +
           '<rect x="396" y="139" width="3" height="112" fill="#F4F6F8"/><rect x="363" y="200" width="68" height="3" fill="#F4F6F8"/>')
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#BFC7D0"/>'
            f'<rect x="0" y="282" width="{PW}" height="8" fill="#A4AFBB"/><rect x="0" y="290" width="{PW}" height="3" fill="#8793A0"/>')
    # laptop with speaker notes and a timer (left)
    lap = ('<path d="M12 282 L120 282 L114 276 L18 276 Z" fill="#8A929C"/>'
           '<rect x="22" y="214" width="88" height="62" rx="3" fill="#2B303A"/><rect x="26" y="218" width="80" height="54" rx="1.5" fill="#FFFFFF"/>'
           f'<rect x="26" y="218" width="80" height="9" fill="{n}"/>'
           '<text x="30" y="224.8" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" letter-spacing="0.4">SPEAKER NOTES</text>'
           f'<text x="102" y="224.8" font-family="Inter" font-weight="800" font-size="4.6" fill="{a}" text-anchor="end">10:00</text>'
           '<rect x="30" y="232" width="56" height="3" rx="1" fill="#9AA4B1"/><rect x="30" y="239" width="66" height="3" rx="1" fill="#9AA4B1"/>'
           '<rect x="30" y="246" width="48" height="3" rx="1" fill="#9AA4B1"/>'
           f'<rect x="30" y="255" width="40" height="10" rx="2" fill="{t}"/>'
           '<text x="50" y="261.8" font-family="Inter" font-weight="800" font-size="4" fill="#FFFFFF" text-anchor="middle">REHEARSE</text>')
    # clicker and mug (right)
    clk = ('<rect x="300" y="272" width="26" height="9" rx="4.5" fill="#2B303A"/><circle cx="308" cy="276.5" r="2" fill="#E5534B"/><rect x="314" y="275" width="8" height="3" rx="1.5" fill="#59616E"/>')
    mug = (f'<rect x="404" y="260" width="20" height="22" rx="3" fill="{n}"/><path d="M424 265 Q432 271 424 277" stroke="{n}" stroke-width="3" fill="none"/>'
           + _lantern(414, 272, 0.45, a, "#FFFFFF"))
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{panels}{glow}{scr}{notes}{sign}{cal}{win}{desk}{lap}{clk}{mug}"""

def _rust_blazer(c):
    o = c["outfit"]; sh = c["outfit_shade"]; bl = c["blouse"]; bs = c["blouse_shade"]; a = c["accent"]; n = c["navy"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="rbT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#rbT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L112 640 Z M406 640 L406 566 C402 522 374 494 342 482 L328 640 Z" fill="{sh}"/>
    </g>
    <path d="M168 452 L220 600 L272 452 Q220 470 168 452 Z" fill="{bl}"/>
    <path d="M196 462 Q220 476 244 462" stroke="{bs}" stroke-width="2" fill="none"/>
    <path d="M168 452 L150 470 L184 520 L172 534 L220 610 Z" fill="{sh}"/>
    <path d="M272 452 L290 470 L256 520 L268 534 L220 610 Z" fill="{sh}"/>
    <path d="M168 452 L150 470 L184 520 L172 534 L220 610 M272 452 L290 470 L256 520 L268 534 L220 610" stroke="#7A3524" stroke-width="1.6" fill="none" stroke-linejoin="round"/>
    <circle cx="220" cy="622" r="4" fill="{a}"/><circle cx="219" cy="621" r="1.4" fill="#FFFFFF" opacity="0.6"/>
    <rect x="102" y="560" width="44" height="5" rx="2" fill="#7A3524"/>
    <rect x="300" y="532" width="42" height="5" rx="2" fill="#7A3524" transform="rotate(-6 321 534)"/>
    <rect x="312" y="514" width="8" height="20" rx="3.5" fill="#2B303A" transform="rotate(-6 316 524)"/><circle cx="316" cy="519" r="1.6" fill="#E5534B"/>
    <path d="M200 478 C198 516 206 546 214 566 M240 478 C242 516 234 546 226 566" stroke="{n}" stroke-width="5" fill="none"/>
    <rect x="188" y="562" width="64" height="46" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="188" y="562" width="64" height="11" rx="5" fill="{n}"/><rect x="188" y="568" width="64" height="5" fill="{n}"/>
    <text x="220" y="570.5" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">LANTERNWICK</text>
    <circle cx="203" cy="587" r="8.5" fill="{c["skin"]}"/><path d="M194 588 C193 574 213 574 212 588 C210 580 196 580 194 588 Z" fill="{c["hijab"]}"/>
    <text x="234" y="587" font-family="Inter" font-weight="800" font-size="7.4" fill="#2B3440" text-anchor="middle">LEILA</text>
    <text x="234" y="596" font-family="Inter" font-weight="700" font-size="3.8" fill="#5D6872" text-anchor="middle">COMMS &amp; TRAINING</text>
    <rect x="194" y="601" width="52" height="3" rx="1.5" fill="{a}"/>"""

def _hijab_wrap(c):
    hj = c["hijab"]; hs = c["hijab_shade"]; hl = c["hijab_light"]; us = c["underscarf"]
    face = "M220 200 C168 200 138 244 138 300 C138 362 176 404 220 404 C264 404 302 362 302 300 C302 244 272 200 220 200 Z"
    outline = ("M220 138 C298 138 342 196 340 290 C338 356 346 402 368 452 C330 480 276 492 220 492 "
               "C164 492 110 480 72 452 C94 402 102 356 100 290 C98 196 142 138 220 138 Z")
    # draped tail over the viewer's right shoulder
    tail = (f'<path d="M286 420 C320 440 348 470 352 520 C354 548 344 572 332 586 C318 560 308 520 296 480 Z" fill="{hj}"/>'
            f'<path d="M300 446 C322 468 336 500 336 540 M314 444 C336 470 346 500 344 532" stroke="{hs}" stroke-width="3.5" fill="none" opacity="0.8" stroke-linecap="round"/>')
    wrap = (f'<path d="{outline} {face}" fill="{hj}" fill-rule="evenodd"/>'
            # cream underscarf band framing the forehead
            f'<path d="M150 252 C156 216 186 198 220 198 C254 198 284 216 290 252 C278 228 252 214 220 214 C188 214 162 228 150 252 Z" fill="{us}"/>'
            f'<path d="{face}" fill="none" stroke="{hs}" stroke-width="6"/>'
            # soft folds: crown highlight, chin pleats, a cross-over drape from the viewer's left up to the pin
            f'<path d="M158 168 C188 150 252 150 282 168" stroke="{hl}" stroke-width="6" fill="none" opacity="0.7" stroke-linecap="round"/>'
            f'<path d="M108 372 C126 420 166 446 222 452 M96 410 C130 456 210 470 290 454" stroke="{hs}" stroke-width="4" fill="none" opacity="0.8" stroke-linecap="round"/>'
            f'<path d="M112 438 C170 470 250 470 308 392" stroke="{hl}" stroke-width="5" fill="none" opacity="0.65" stroke-linecap="round"/>'
            f'<path d="M322 300 C328 340 330 372 340 410" stroke="{hs}" stroke-width="3.5" fill="none" opacity="0.8" stroke-linecap="round"/>'
            # pearl pin where the drape is fixed
            f'<circle cx="306" cy="392" r="6" fill="#F7F2EA" stroke="#C9BFAF" stroke-width="1"/><circle cx="304" cy="390" r="2" fill="#FFFFFF"/>')
    return tail + wrap


def _thorn_sprig(x, y, k=1.0, col="#7FB27A", berry="#D9534F"):
    """Small hawthorn sprig: stem, three leaves, two berries."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-10 8 C-4 2 4 -2 12 -8" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round"/>'
            f'<path d="M-4 3 C-8 -4 -4 -9 0 -8 C0 -3 -1 0 -4 3 Z M3 -1 C2 -9 8 -12 11 -9 C9 -5 7 -2 3 -1 Z M1 1 C6 2 10 6 8 9 C4 8 2 5 1 1 Z" fill="{col}"/>'
            f'<circle cx="12" cy="-8" r="2.6" fill="{berry}"/><circle cx="8" cy="-11" r="2.2" fill="{berry}"/></g>')

def _joinery_workshop(c):
    a = c["accent"]; g = c["green"]; oak = "#C99A5E"; oak_d = "#A8783F"
    glow = '<circle cx="220" cy="240" r="170" fill="#FFF6E6" opacity="0.28"/>'
    boards = ''.join(f'<rect x="0" y="{y}" width="{PW}" height="1.4" fill="#A9875D" opacity="0.35"/>' for y in range(26, 282, 26))
    knots = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="2" fill="#A9875D" opacity="0.35"/>' for x, y in [(150, 100), (300, 62), (120, 214), (330, 170)])
    sign = (f'<rect x="146" y="16" width="148" height="56" rx="7" fill="{g}" stroke="#1C3328" stroke-width="2.5"/>'
            + _thorn_sprig(170, 44, 1.15, "#9BCB8F", a) +
            '<text x="238" y="42" font-family="Inter" font-weight="800" font-size="12.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">THORNMERE</text>'
            f'<text x="238" y="57" font-family="Inter" font-weight="800" font-size="6.4" fill="{a}" text-anchor="middle" letter-spacing="1.6">JOINERY · WORKSHOP</text>')
    # peg rail with tools (top left): chisels, tenon saw, mallet
    rail = '<rect x="6" y="20" width="126" height="8" rx="2" fill="#8A6438"/>'
    for i, x in enumerate((16, 28, 40, 52)):
        rail += (f'<rect x="{x}" y="28" width="7" height="22" rx="2.5" fill="{(a, "#D9A55B", a, "#D9A55B")[i]}"/>'
                 f'<rect x="{x+1.5}" y="50" width="4" height="{22 + i*3}" fill="#B9C1C8"/>')
    rail += ('<path d="M70 30 L120 30 L120 46 Q96 52 70 50 Z" fill="#C9CFD5" stroke="#9AA3AB" stroke-width="1"/>'
             '<rect x="62" y="28" width="12" height="24" rx="4" fill="#8A5A2E"/><rect x="66" y="22" width="4" height="8" fill="#8A6438"/>'
             '<rect x="70" y="30" width="50" height="4" fill="#6E7780"/>'
             '<rect x="96" y="56" width="26" height="14" rx="3" fill="#C99A5E"/><rect x="107" y="70" width="5" height="26" rx="2" fill="#8A6438"/>')
    # pinned drawing: two alcove units either side of a chimney breast with dimension lines
    dwg = ('<rect x="8" y="110" width="118" height="92" fill="#F7F4EC" stroke="#CFC6B4" stroke-width="1.5" transform="rotate(-2 67 156)"/>'
           '<g transform="rotate(-2 67 156)">'
           f'<circle cx="67" cy="114" r="3" fill="{a}"/>'
           '<text x="14" y="125" font-family="Inter" font-weight="800" font-size="5.4" fill="#2B3440" letter-spacing="0.4">NADIA · ALCOVE UNITS</text>'
           '<text x="120" y="125" font-family="Inter" font-weight="700" font-size="4.2" fill="#7A8490" text-anchor="end">REV 3</text>'
           '<rect x="52" y="134" width="30" height="58" fill="#E6DED0" stroke="#5D6872" stroke-width="1"/>'
           '<rect x="18" y="140" width="32" height="52" fill="none" stroke="#3D6B9E" stroke-width="1.2"/>'
           '<rect x="84" y="140" width="32" height="52" fill="none" stroke="#3D6B9E" stroke-width="1.2"/>'
           + ''.join(f'<path d="M18 {y} L50 {y} M84 {y} L116 {y}" stroke="#3D6B9E" stroke-width="1"/>' for y in (153, 166, 179)) +
           '<path d="M18 197 L50 197 M84 197 L116 197" stroke="#E5534B" stroke-width="0.9"/>'
           '<path d="M18 195 L18 199 M50 195 L50 199 M84 195 L84 199 M116 195 L116 199" stroke="#E5534B" stroke-width="0.9"/>'
           '</g>')
    # window onto the yard: timber stack under a lean-to (top right)
    win = ('<rect x="322" y="16" width="112" height="96" rx="3" fill="#F2EADC"/>'
           '<defs><linearGradient id="jsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFD9EA"/><stop offset="1" stop-color="#EAF2F6"/></linearGradient></defs>'
           '<rect x="327" y="21" width="102" height="86" fill="url(#jsky)"/>'
           '<path d="M327 70 L360 58 L400 64 L429 54 L429 80 L327 80 Z" fill="#9CBF8E"/>'
           '<rect x="327" y="78" width="102" height="29" fill="#B3A58C"/>'
           '<path d="M338 62 L420 56 L420 60 L338 66 Z" fill="#6E7780"/><rect x="340" y="64" width="3" height="34" fill="#6E7780"/><rect x="415" y="58" width="3" height="40" fill="#6E7780"/>'
           + ''.join(f'<rect x="346" y="{y}" width="66" height="5" fill="{(oak, oak_d)[i % 2]}"/><rect x="{352 + (i*11) % 40}" y="{y+5}" width="4" height="2" fill="#7A5A35"/>' for i, y in enumerate(range(70, 98, 7))) +
           '<rect x="376" y="21" width="3" height="86" fill="#F2EADC"/><rect x="327" y="62" width="102" height="3" fill="#F2EADC"/>')
    # clipboard cut list with ticks and a sticky note (right)
    cut = ('<rect x="330" y="128" width="96" height="112" rx="4" fill="#B98B55"/><rect x="366" y="122" width="24" height="12" rx="3" fill="#6E7780"/>'
           '<rect x="336" y="136" width="84" height="98" fill="#FFFFFF"/>'
           f'<rect x="336" y="136" width="84" height="12" fill="{g}"/>'
           '<text x="378" y="144.8" font-family="Inter" font-weight="800" font-size="5.8" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">CUT LIST</text>')
    parts = ["SIDE", "SIDE", "SHELF", "SHELF", "TOP", "FRAME", "PLINTH"]
    for i, p in enumerate(parts):
        y = 156 + i * 11
        cut += (f'<text x="340" y="{y+3}" font-family="Inter" font-weight="700" font-size="4.6" fill="#2B3440">{p}</text>'
                f'<rect x="368" y="{y-1}" width="{22 + (i*7) % 14}" height="3" rx="1" fill="#B9C1CC"/>')
        if i < 5:
            cut += f'<path d="M406 {y} L409 {y+3} L415 {y-3}" stroke="#2E9E5B" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
        else:
            cut += f'<circle cx="410" cy="{y+0.5}" r="2.6" fill="none" stroke="#E5534B" stroke-width="1.2"/>'
    note = (f'<rect x="352" y="246" width="58" height="32" fill="#F6D86B" transform="rotate(4 381 262)"/>'
            '<text x="381" y="259" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle" transform="rotate(4 381 262)">MEASURE TWICE</text>'
            '<text x="381" y="268" font-family="Inter" font-weight="700" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(4 381 262)">BY HAND</text>')
    # extraction duct down the far left
    duct = ('<rect x="0" y="206" width="16" height="76" fill="#AEB6BE"/>'
            + ''.join(f'<rect x="0" y="{y}" width="16" height="2" fill="#8E979F"/>' for y in range(212, 282, 8)) +
            f'<rect x="20" y="208" width="44" height="14" rx="2" fill="{a}"/>'
            '<text x="42" y="217.2" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.4">EXTRACTION ON</text>')
    # workbench
    bench = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#7A5634"/>'
             f'<rect x="0" y="282" width="{PW}" height="12" fill="{oak}"/><rect x="0" y="294" width="{PW}" height="4" fill="{oak_d}"/>'
             + ''.join(f'<path d="M{x} 285 Q{x+30} 283 {x+60} 286" stroke="#B5864C" stroke-width="1" fill="none" opacity="0.7"/>' for x in range(4, PW, 70)))
    # tablet with the quote draft (left of bench)
    tab = ('<rect x="20" y="226" width="0" height="0"/>'
           '<g transform="rotate(-8 74 262)"><rect x="34" y="236" width="82" height="52" rx="4" fill="#2B303A"/><rect x="38" y="240" width="74" height="44" rx="2" fill="#FFFFFF"/>'
           f'<rect x="38" y="240" width="74" height="9" fill="{g}"/>'
           '<text x="42" y="246.8" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" letter-spacing="0.4">QUOTE · DRAFT</text>'
           '<rect x="42" y="253" width="50" height="3" rx="1" fill="#9AA4B1"/><rect x="42" y="259" width="58" height="3" rx="1" fill="#9AA4B1"/><rect x="42" y="265" width="40" height="3" rx="1" fill="#9AA4B1"/>'
           f'<rect x="42" y="271" width="42" height="9" rx="2" fill="{a}"/>'
           '<text x="63" y="277.2" font-family="Inter" font-weight="800" font-size="4" fill="#FFFFFF" text-anchor="middle">YOUR PRICE</text></g>')
    # hand plane and shavings (right of bench), square, mug
    plane = ('<path d="M376 280 q6 -12 14 -4 q-6 2 -4 6 M382 282 q8 -8 12 0" stroke="#E2BE85" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    mug = (f'<rect x="404" y="262" width="20" height="20" rx="3" fill="{g}"/><path d="M424 266 Q432 272 424 278" stroke="{g}" stroke-width="3" fill="none"/>'
           + _thorn_sprig(413, 273, 0.5, "#9BCB8F", a))
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{boards}{knots}{glow}{rail}{dwg}{sign}{win}{cut}{note}{duct}{bench}{tab}{plane}{mug}"""

def _joiner_apron(c):
    o = c["outfit"]; sh = c["outfit_shade"]; ap = c["apron"]; aps = c["apron_shade"]; a = c["accent"]; g = c["green"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    bib = "M156 500 L284 500 L292 640 L148 640 Z"
    return f"""
    <defs><clipPath id="jaT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#jaT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
    </g>
    <path d="M184 446 Q220 474 256 446" stroke="{sh}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M188 448 Q220 470 252 448 Z" fill="{c["skin_shade"]}"/>
    <rect x="214" y="462" width="12" height="40" rx="3" fill="{sh}"/>
    <circle cx="220" cy="472" r="2.6" fill="#E9E2D4"/><circle cx="220" cy="486" r="2.6" fill="#E9E2D4"/>
    <path d="M170 452 C164 470 160 486 158 502 M270 452 C276 470 280 486 282 502" stroke="#6B4A2B" stroke-width="7" fill="none" stroke-linecap="round"/>
    <circle cx="158" cy="503" r="5" fill="none" stroke="#C9A44A" stroke-width="2.4"/><circle cx="282" cy="503" r="5" fill="none" stroke="#C9A44A" stroke-width="2.4"/>
    <path d="{bib}" fill="{ap}"/>
    <path d="M156 500 L284 500" stroke="{aps}" stroke-width="3"/>
    <path d="M160 506 L280 506 M152 600 L288 600" stroke="{aps}" stroke-width="1.6" stroke-dasharray="4 3"/>
    <rect x="168" y="524" width="46" height="40" rx="3" fill="{aps}"/><path d="M168 530 L214 530" stroke="#8C6A40" stroke-width="1.4" stroke-dasharray="3 2"/>
    <rect x="176" y="506" width="7" height="26" rx="1" fill="#E3B23C" transform="rotate(-8 180 519)"/><path d="M176 506 L183 506 L179.5 500 Z" fill="#E9D3A8" transform="rotate(-8 180 519)"/>
    <rect x="190" y="512" width="16" height="20" rx="1.5" fill="#F2D36B"/>
    {''.join(f'<path d="M190 {y} L196 {y}" stroke="#2B3440" stroke-width="0.9"/>' for y in range(515, 532, 3))}
    <rect x="232" y="522" width="44" height="24" rx="4" fill="{g}"/>
    <text x="254" y="532" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">THORNMERE</text>
    <text x="254" y="541" font-family="Inter" font-weight="800" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="0.8">TOMAS</text>
    <path d="M182 580 L258 580" stroke="{aps}" stroke-width="2"/>
    <rect x="240" y="566" width="22" height="14" rx="2" fill="#B9C1C8"/><rect x="236" y="560" width="6" height="22" rx="1" fill="#8A5A2E"/>"""

def _sandy_swept_grey(c):
    h = c["hair"]; hl = c["hair_light"]; gr = c["hair_grey"]
    top = (f'<path d="M128 268 C116 196 158 140 222 138 C288 140 328 192 314 266 C310 240 300 220 286 210 '
           f'C262 204 240 200 218 202 C196 202 172 206 154 214 C140 226 132 244 128 268 Z" fill="{h}"/>')
    temples = (f'<path d="M128 268 C126 250 130 234 140 222 C144 238 144 256 142 284 C136 284 130 280 128 268 Z" fill="{gr}"/>'
               f'<path d="M314 266 C316 250 312 234 302 222 C298 238 298 256 300 284 C306 284 312 280 314 266 Z" fill="{gr}"/>')
    strands = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.7"/>' for d in (
        "M160 200 C176 170 210 156 246 158", "M200 196 C222 176 258 170 290 186", "M150 222 C164 196 196 182 226 182",
        "M240 190 C262 186 282 192 298 206"))
    greys = ''.join(f'<path d="{d}" stroke="{gr}" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.8"/>' for d in (
        "M176 186 C196 170 220 164 240 166", "M262 176 C278 180 292 190 300 202"))
    # carpenter's pencil tucked behind the viewer's right ear
    pencil = ('<g transform="rotate(-38 326 262)"><rect x="304" y="257.5" width="44" height="9" rx="1.5" fill="#E3B23C"/>'
              '<path d="M348 257.5 L358 262 L348 266.5 Z" fill="#E9D3A8"/><path d="M354 260.1 L358 262 L354 263.9 Z" fill="#3A3A3A"/>'
              '<rect x="304" y="257.5" width="5" height="9" fill="#C08F2A"/></g>')
    return top + temples + strands + greys + pencil


def _blackberry(x, y, k=1.0, leaf="#7FB27A", berry="#3B2A4A"):
    """Small bramble sprig: two leaves and a blackberry cluster."""
    drupes = ''.join(f'<circle cx="{dx}" cy="{dy}" r="2.3" fill="{berry}"/>' for dx, dy in [(0, 0), (3.6, 0.4), (-3.6, 0.4), (1.8, 3.4), (-1.8, 3.4), (0, -3), (0, 6)])
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-12 -10 C-6 -6 -2 -4 0 -4" stroke="{leaf}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'<path d="M-14 -12 C-20 -18 -14 -24 -8 -20 C-6 -16 -8 -12 -14 -12 Z M-4 -10 C-2 -18 6 -20 8 -14 C4 -10 0 -10 -4 -10 Z" fill="{leaf}"/>'
            f'{drupes}<circle cx="-1" cy="-1" r="0.9" fill="#FFFFFF" opacity="0.5"/></g>')

def _travel_agency(c):
    a = c["accent"]; n = c["navy"]; plum = c["plum"]
    glow = '<circle cx="220" cy="230" r="170" fill="#FFFFFF" opacity="0.30"/>'
    dado = f'<rect x="0" y="236" width="{PW}" height="46" fill="#D8CDBB"/><rect x="0" y="234" width="{PW}" height="3" fill="#BFB29C"/>'
    sign = (f'<rect x="140" y="16" width="160" height="56" rx="7" fill="{plum}" stroke="#3A2340" stroke-width="2.5"/>'
            + _blackberry(166, 46, 1.05, "#9BCB8F", "#1E1424") +
            '<text x="236" y="42" font-family="Inter" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">BRAMBLEGATE</text>'
            f'<text x="236" y="57" font-family="Inter" font-weight="800" font-size="6.4" fill="{a}" text-anchor="middle" letter-spacing="1.6">TRAVEL · HIGH STREET</text>')
    # pinned trip map (top left): sea, a stylised coast, two pins and a dashed route
    tmap = ('<g transform="rotate(-2 66 70)">'
            '<rect x="8" y="16" width="118" height="100" fill="#FFFFFF" stroke="#CFC6B4" stroke-width="1.5"/>'
            '<rect x="13" y="30" width="108" height="80" fill="#BFDDEB"/>'
            '<path d="M70 30 L121 30 L121 110 L84 110 C80 100 86 92 80 86 C74 80 78 70 72 62 C68 54 74 44 70 30 Z" fill="#E7D9B4"/>'
            '<path d="M84 110 C86 104 96 102 108 104 L121 103" stroke="#D6C08E" stroke-width="1.2" fill="none"/>'
            f'<path d="M76 58 C88 66 96 80 100 98" stroke="{a}" stroke-width="1.6" fill="none" stroke-dasharray="3 2.5"/>'
            f'<circle cx="76" cy="58" r="4" fill="{plum}"/><circle cx="76" cy="58" r="1.5" fill="#FFFFFF"/>'
            f'<circle cx="100" cy="100" r="4" fill="{plum}"/><circle cx="100" cy="100" r="1.5" fill="#FFFFFF"/>'
            '<text x="74" y="50" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="end">LISBON</text>'
            '<text x="94" y="94" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="end">ALGARVE</text>'
            '<text x="16" y="26" font-family="Inter" font-weight="800" font-size="5.6" fill="#2B3440" letter-spacing="0.4">FRANK\'S 70TH · 7 GUESTS</text>'
            f'<circle cx="67" cy="18" r="3" fill="{a}"/></g>')
    # sticky note under the map
    note = (f'<rect x="20" y="128" width="62" height="34" fill="#F6D86B" transform="rotate(-4 51 145)"/>'
            '<g transform="rotate(-4 51 145)"><text x="51" y="142" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle">ENTRY RULES?</text>'
            '<text x="51" y="151" font-family="Inter" font-weight="700" font-size="4.4" fill="#2B3440" text-anchor="middle">OFFICIAL SOURCES</text></g>')
    # departures board (top right)
    rows = [("CHECK-IN", "ENQUIRY", "#F2C230"), ("SCHEDULED", "ITINERARY", "#F2C230"), ("GO TO GATE", "CHECKS", "#7EE787"),
            ("BOARDING", "TRAVEL PACK", "#7EE787"), ("DELAYED", "REBOOK", "#FF8A7A"), ("LANDED", "FOLLOW-UP", "#9FD3FF")]
    board = (f'<rect x="318" y="14" width="116" height="112" rx="4" fill="#16181E" stroke="#3A3F4A" stroke-width="2"/>'
             f'<rect x="318" y="14" width="116" height="14" rx="4" fill="{n}"/>'
             '<text x="376" y="24" font-family="Inter" font-weight="800" font-size="6.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">DEPARTURES</text>')
    for i, (st, it, col) in enumerate(rows):
        y = 40 + i * 14.5
        board += (f'<rect x="323" y="{y-8}" width="106" height="12" rx="1.5" fill="#22262E"/>'
                  f'<text x="327" y="{y}" font-family="Inter" font-weight="700" font-size="5.2" fill="#E8E8E8" letter-spacing="0.3">{it}</text>'
                  f'<text x="425" y="{y}" font-family="Inter" font-weight="800" font-size="5.2" fill="{col}" text-anchor="end" letter-spacing="0.3">{st}</text>')
    # brochure rack (right, below the board)
    rack = '<rect x="336" y="140" width="92" height="88" rx="3" fill="#B9C1CC"/><rect x="340" y="144" width="84" height="80" fill="#E9EDF2"/>'
    cols = [("#2D8FB8", "#F2C230", a, "#2E9E5B"), (plum, "#F28C5A", "#3D6B9E", "#E5534B"), ("#2E9E5B", a, "#2D8FB8", "#F2C230")]
    for r, row in enumerate(cols):
        y = 148 + r * 26
        for j, cc in enumerate(row):
            x = 344 + j * 20
            rack += (f'<rect x="{x}" y="{y}" width="17" height="22" rx="1.5" fill="{cc}"/>'
                     f'<rect x="{x+2}" y="{y+13}" width="13" height="5" fill="#FFFFFF" opacity="0.85"/>'
                     f'<circle cx="{x+8.5}" cy="{y+7}" r="3.5" fill="#FFFFFF" opacity="0.35"/>')
        rack += f'<rect x="340" y="{y+21}" width="84" height="3" fill="#8E97A3"/>'
    # wall clocks (left, above dado): HOME and LISBON
    def clock(x, lbl, hh, mm):
        import math
        ha = math.radians(hh * 30 + mm * 0.5 - 90); ma = math.radians(mm * 6 - 90)
        return (f'<circle cx="{x}" cy="196" r="15" fill="#FFFFFF" stroke="{n}" stroke-width="2.5"/>'
                f'<path d="M{x} 196 L{x + 8*math.cos(ha):.1f} {196 + 8*math.sin(ha):.1f} M{x} 196 L{x + 11*math.cos(ma):.1f} {196 + 11*math.sin(ma):.1f}" stroke="#2B3440" stroke-width="1.8" stroke-linecap="round"/>'
                f'<circle cx="{x}" cy="196" r="1.6" fill="{a}"/>'
                f'<text x="{x}" y="222" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" letter-spacing="0.6">{lbl}</text>')
    clocks = clock(30, "HOME", 10, 10) + clock(76, "LISBON", 10, 10)
    # desk
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#8C6B4C"/>'
            f'<rect x="0" y="282" width="{PW}" height="12" fill="#E8E1D6"/><rect x="0" y="294" width="{PW}" height="4" fill="#C9BFAF"/>')
    # laptop with the itinerary draft (left)
    lap = ('<g transform="rotate(-6 70 262)"><rect x="28" y="228" width="88" height="56" rx="4" fill="#2B303A"/><rect x="32" y="232" width="80" height="48" rx="2" fill="#FFFFFF"/>'
           f'<rect x="32" y="232" width="80" height="9" fill="{n}"/>'
           '<text x="36" y="238.8" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" letter-spacing="0.4">ITINERARY · DRAFT</text>'
           '<text x="36" y="248" font-family="Inter" font-weight="700" font-size="3.8" fill="#2B3440">DAY 1  LISBON</text>'
           '<rect x="36" y="251" width="56" height="2.6" rx="1" fill="#9AA4B1"/>'
           '<text x="36" y="259" font-family="Inter" font-weight="700" font-size="3.8" fill="#2B3440">DAY 5  ALGARVE</text>'
           '<rect x="36" y="262" width="48" height="2.6" rx="1" fill="#9AA4B1"/>'
           f'<rect x="36" y="268" width="50" height="9" rx="2" fill="{a}"/>'
           '<text x="61" y="274.2" font-family="Inter" font-weight="800" font-size="4" fill="#FFFFFF" text-anchor="middle">CHECK, THEN SEND</text>'
           '<rect x="22" y="284" width="100" height="5" rx="2" fill="#4A505C"/></g>')
    # small globe and mug (right)
    globe = ('<rect x="372" y="276" width="20" height="6" rx="2" fill="#6B4A2B"/><rect x="380" y="262" width="4" height="16" fill="#8A6A3E"/>'
             '<circle cx="382" cy="250" r="15" fill="#5BA7D1"/>'
             '<path d="M372 244 C376 238 384 240 386 246 C384 252 378 252 374 256 C370 252 370 248 372 244 Z M388 252 C392 250 396 254 394 260 C390 260 388 256 388 252 Z" fill="#8CC47A"/>'
             '<path d="M365 250 A17 17 0 0 0 399 250" stroke="#C9A44A" stroke-width="2" fill="none"/>')
    mug = (f'<rect x="404" y="262" width="20" height="20" rx="3" fill="{plum}"/><path d="M424 266 Q432 272 424 278" stroke="{plum}" stroke-width="3" fill="none"/>'
           + _blackberry(414, 273, 0.45, "#9BCB8F", "#F4EFE6"))
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{dado}{sign}{tmap}{note}{board}{rack}{clocks}{desk}{lap}{globe}{mug}"""

def _agency_cardigan(c):
    o = c["outfit"]; sh = c["outfit_shade"]; s = c["shirt"]; ss = c["shirt_shade"]; a = c["accent"]; n = c["navy"]; plum = c["plum"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="acT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#acT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      {''.join(f'<path d="M{x} 470 L{x} 640" stroke="{sh}" stroke-width="1.4" opacity="0.6"/>' for x in range(60, 400, 12))}
    </g>
    <path d="M170 448 L220 476 L270 448 L262 640 L178 640 Z" fill="{s}"/>
    <path d="M176 446 L220 476 L196 494 Z M264 446 L220 476 L244 494 Z" fill="{ss}"/>
    <path d="M178 446 L220 474 L200 490 Z M262 446 L220 474 L240 490 Z" fill="#FFFFFF" opacity="0.6"/>
    <path d="M212 476 L228 476 L232 488 L220 494 L208 488 Z" fill="{n}"/>
    <path d="M210 490 L230 490 L236 600 L220 616 L204 600 Z" fill="{n}"/>
    {''.join(f'<path d="M208 {y} L232 {y+6}" stroke="{a}" stroke-width="1.6" opacity="0.8"/>' for y in range(500, 600, 14))}
    <path d="M168 448 C150 500 164 560 178 640 L196 640 C186 576 182 520 200 490 Z" fill="{o}"/>
    <path d="M272 448 C290 500 276 560 262 640 L244 640 C254 576 258 520 240 490 Z" fill="{o}"/>
    <path d="M168 448 C150 500 164 560 178 640 M272 448 C290 500 276 560 262 640" stroke="{sh}" stroke-width="3" fill="none"/>
    {''.join(f'<circle cx="{255 - (y-540)*0.12:.1f}" cy="{y}" r="4" fill="#6B4A2B"/>' for y in (560, 596, 628))}
    <rect x="276" y="520" width="58" height="28" rx="4" fill="{plum}"/>
    <text x="305" y="531.5" font-family="Inter" font-weight="800" font-size="5.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">BRAMBLEGATE</text>
    <text x="305" y="541.5" font-family="Inter" font-weight="800" font-size="5.8" fill="{a}" text-anchor="middle" letter-spacing="0.8">DANIEL</text>
    <g transform="rotate(-14 120 548)">
      <rect x="104" y="532" width="30" height="20" rx="3" fill="#F2C230"/>
      <circle cx="110" cy="542" r="2.4" fill="{o}"/>
      <path d="M110 542 C104 534 104 524 110 518" stroke="#6B4A2B" stroke-width="1.6" fill="none"/>
      <text x="123" y="545" font-family="Inter" font-weight="800" font-size="5.4" fill="{n}" text-anchor="middle">LIS</text>
    </g>"""

def _side_part_waves(c):
    h = c["hair"]; hl = c["hair_light"]
    top = (f'<path d="M126 272 C112 196 160 140 224 138 C292 140 330 196 316 270 C312 244 302 224 288 214 '
           f'C266 206 244 204 222 206 C198 206 176 204 160 196 C144 212 132 240 126 272 Z" fill="{h}"/>')
    # deep side part on the viewer's left, with the top swept across
    part = f'<path d="M168 152 C164 168 160 184 158 198" stroke="{c["skin_shade"]}" stroke-width="2.6" fill="none" opacity="0.7" stroke-linecap="round"/>'
    sweep = (f'<path d="M170 150 C220 126 296 140 318 206 C300 186 268 176 236 180 C212 182 190 190 172 200 C170 184 168 166 170 150 Z" fill="{h}"/>')
    waves = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3.2" fill="none" stroke-linecap="round" opacity="0.75"/>' for d in (
        "M182 160 C210 144 250 144 282 162", "M184 174 C214 160 252 160 290 178", "M190 188 C220 176 258 176 300 194",
        "M140 230 C144 214 150 204 158 198"))
    sides = (f'<path d="M126 272 C124 256 126 242 132 230 C136 248 138 266 138 288 C132 288 128 282 126 272 Z" fill="{h}"/>'
             f'<path d="M316 270 C318 254 316 240 310 228 C306 246 304 264 304 288 C310 288 314 282 316 270 Z" fill="{h}"/>')
    return top + sweep + sides + part + waves


def _quill(x, y, k=1.0, col="#FFFFFF", nib="#C8643E"):
    """Small feather quill icon, nib at bottom left, centred near x, y."""
    return (f'<g transform="translate({x} {y}) scale({k}) rotate(-35)">'
            f'<path d="M0 -16 C7 -10 8 2 2 14 L0 16 L-2 14 C-8 2 -7 -10 0 -16 Z" fill="{col}"/>'
            f'<path d="M0 -12 L0 20" stroke="{nib}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<path d="M0 -6 L4 -9 M0 0 L5 -3 M0 6 L4 3 M0 -6 L-4 -9 M0 0 L-5 -3" stroke="{nib}" stroke-width="0.7" opacity="0.7"/></g>')

def _interiors_studio(c):
    a = c["accent"]; ink = c["ink"]; sage = c["outfit"]; mus = c["top"]
    glow = '<circle cx="220" cy="230" r="170" fill="#FFFFFF" opacity="0.32"/>'
    # limewash texture: soft blotches on the plaster wall
    wash = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#FFFFFF" opacity="0.13"/>' for x, y, rx, ry in (
        (40, 180, 60, 30), (400, 60, 50, 26), (110, 40, 40, 18), (330, 200, 46, 22), (230, 120, 70, 30)))
    sign = (f'<rect x="142" y="16" width="156" height="54" rx="27" fill="{ink}"/>'
            + _quill(170, 43, 0.95, "#F2EADF", a) +
            '<text x="236" y="41" font-family="Inter" font-weight="800" font-size="12.5" fill="#F2EADF" text-anchor="middle" letter-spacing="0.8">QUILLMOOR</text>'
            f'<text x="236" y="56" font-family="Inter" font-weight="800" font-size="6.2" fill="{mus}" text-anchor="middle" letter-spacing="1.8">INTERIORS · STUDIO</text>')
    # sample board (top left): cork board with fabric swatches, paint chips, a timber offcut and a concept print
    board = ('<g transform="rotate(-2 66 82)">'
             '<rect x="6" y="14" width="122" height="134" rx="3" fill="#C9A77C" stroke="#A9865B" stroke-width="2"/>'
             '<text x="67" y="26" font-family="Inter" font-weight="800" font-size="5.4" fill="#3A2E22" text-anchor="middle" letter-spacing="0.4">RUTH &amp; OWEN · GROUND FLOOR</text>'
             # concept print
             '<rect x="12" y="32" width="58" height="46" fill="#FFFFFF"/><rect x="15" y="35" width="52" height="34" fill="#E7DCCB"/>'
             '<rect x="15" y="58" width="52" height="11" fill="#B88C5E"/><rect x="22" y="48" width="30" height="12" rx="4" fill="#7E9479"/>'
             '<rect x="54" y="38" width="9" height="16" fill="#F7F1E6" stroke="#C9BBA4" stroke-width="0.8"/>'
             f'<text x="41" y="75.5" font-family="Inter" font-weight="800" font-size="4.4" fill="{a}" text-anchor="middle" letter-spacing="0.4">CONCEPT ONLY</text>'
             # fabric swatches with pinked edges
             + ''.join(f'<rect x="{x}" y="{y}" width="24" height="20" fill="{col}" stroke="#FFFFFF" stroke-width="1.2" stroke-dasharray="2 1.5"/>'
                       for x, y, col in ((76, 34, "#5E6E4E"), (100, 36, "#D9C9A8"), (76, 58, mus), (100, 60, "#8C4A3A")))
             + '<path d="M80 40 L96 52 M80 46 L92 54 M84 38 L96 46" stroke="#FFFFFF" stroke-width="0.8" opacity="0.4"/>'
             # paint chips
             + ''.join(f'<rect x="{14 + i*14}" y="86" width="12" height="22" fill="{col}" stroke="#D8CDBB" stroke-width="0.8"/>'
                       for i, col in enumerate(("#F7F3EA", "#F1EADB", "#EDE5D3", "#E6DCC7")))
             # timber offcut
             + '<rect x="72" y="88" width="48" height="16" rx="2" fill="#B98A57"/>'
             + ''.join(f'<path d="M74 {y} C90 {y-2} 104 {y+2} 118 {y}" stroke="#8E6338" stroke-width="0.9" fill="none"/>' for y in (92, 96, 100))
             # string of the hanging tag + note
             + '<rect x="14" y="114" width="52" height="28" fill="#F6D86B" transform="rotate(3 40 128)"/>'
             '<g transform="rotate(3 40 128)"><text x="40" y="126" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">CHECK IMAGE</text>'
             '<text x="40" y="134" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">RIGHTS</text></g>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="2.2" fill="{a}"/>' for x, y in ((41, 33), (88, 35), (112, 37), (26, 87), (96, 89), (40, 115)))
             + '<rect x="74" y="112" width="48" height="30" fill="#FFFFFF"/><path d="M78 136 L90 120 L100 130 L106 124 L118 136 Z" fill="#9DB49A"/><circle cx="110" cy="119" r="3.5" fill="#F2C230"/>'
             '<text x="98" y="141" font-family="Inter" font-weight="700" font-size="3.6" fill="#5A6070" text-anchor="middle">OWN PHOTO</text>'
             '</g>')
    # three large white sample boards (top right), each with a sun / moon / lamp mark for the light test
    whites = ''
    for i, (col, lbl) in enumerate((("#F8F5EE", "A"), ("#F3EEE2", "B"), ("#EEE9E0", "C"))):
        x = 322 + i * 38
        whites += (f'<rect x="{x}" y="20" width="32" height="44" fill="{col}" stroke="#CFC3AF" stroke-width="1.4"/>'
                   f'<circle cx="{x+16}" cy="17" r="2" fill="{ink}"/>'
                   f'<text x="{x+16}" y="57" font-family="Inter" font-weight="800" font-size="6" fill="#8A7F70" text-anchor="middle">{lbl}</text>')
    whites += ('<text x="378" y="76" font-family="Inter" font-weight="800" font-size="5.4" fill="#4A4038" text-anchor="middle" letter-spacing="0.8">WHICH WHITE? · NORTH LIGHT</text>'
               '<g transform="translate(340 86)"><circle r="5" fill="#F2C230"/><text x="9" y="2.4" font-family="Inter" font-weight="700" font-size="5" fill="#4A4038">AM</text></g>'
               '<g transform="translate(376 86)"><circle r="5" fill="#E9925A"/><text x="9" y="2.4" font-family="Inter" font-weight="700" font-size="5" fill="#4A4038">DUSK</text></g>'
               '<g transform="translate(414 86)"><path d="M-5 3 L5 3 L3 -4 L-3 -4 Z" fill="#F2B84B"/><text x="8" y="2.4" font-family="Inter" font-weight="700" font-size="5" fill="#4A4038">LAMP</text></g>')
    # floor plan sketch (right, middle) with the sofa route
    plan = ('<g transform="rotate(2 380 156)">'
            '<rect x="332" y="104" width="100" height="86" fill="#FFFFFF" stroke="#CFC6B4" stroke-width="1.4"/>'
            '<path d="M340 116 L424 116 L424 182 L340 182 Z M340 150 L376 150 M394 150 L424 150" stroke="#3A4450" stroke-width="2" fill="none"/>'
            '<path d="M376 150 A18 18 0 0 1 394 150" stroke="#3A4450" stroke-width="0.9" fill="none"/>'
            f'<path d="M330 172 C352 172 368 166 384 158 C394 150 400 138 404 128" stroke="{a}" stroke-width="1.6" fill="none" stroke-dasharray="3 2.4"/>'
            f'<path d="M400 132 L404 126 L407 133" stroke="{a}" stroke-width="1.6" fill="none"/>'
            f'<rect x="398" y="120" width="20" height="9" rx="2" fill="{sage}"/>'
            '<text x="382" y="112" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" letter-spacing="0.4">SOFA ROUTE?</text>'
            '<text x="356" y="178" font-family="Inter" font-weight="700" font-size="4.2" fill="#5A6070">HALL</text>'
            f'<circle cx="382" cy="105" r="2.6" fill="{a}"/></g>')
    note = ('<rect x="352" y="198" width="66" height="30" fill="#BFE0D2" transform="rotate(-3 385 213)"/>'
            '<g transform="rotate(-3 385 213)"><text x="385" y="211" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle">MEASURE ON SITE</text>'
            '<text x="385" y="220" font-family="Inter" font-weight="700" font-size="4.4" fill="#2B3440" text-anchor="middle">TAPE · NOT PHOTO</text></g>')
    # sample library shelf (left, above the desk)
    shelf = '<rect x="10" y="226" width="110" height="4" fill="#8E6A45"/>'
    books = [("#7E9479", 14), (mus, 12), ("#8C4A3A", 16), ("#3E5560", 13), ("#D9C9A8", 15), (a, 12), ("#5E6E4E", 14)]
    x = 14
    for col, w in books:
        shelf += f'<rect x="{x}" y="{226 - 32 + (w % 3) * 2}" width="{w - 2}" height="{32 - (w % 3) * 2}" fill="{col}"/><rect x="{x+2}" y="{204 + (w % 3)}" width="{w - 6}" height="3" fill="#FFFFFF" opacity="0.45"/>'
        x += w
    # rolled fabric samples on the shelf end
    shelf += ''.join(f'<ellipse cx="{x0}" cy="219" rx="5" ry="7" fill="{col}" stroke="#FFFFFF" stroke-width="0.8"/>' for x0, col in ((114, "#C9B48C"),))
    # desk (pale oak)
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#A98058"/>'
            f'<rect x="0" y="282" width="{PW}" height="12" fill="#D9B98E"/><rect x="0" y="294" width="{PW}" height="4" fill="#B9946A"/>')
    # paint fan deck (left on the desk)
    fan = ''.join(f'<rect x="40" y="226" width="12" height="56" rx="3" fill="{col}" stroke="#FFFFFF" stroke-width="0.8" transform="rotate({ang} 46 278)"/>'
                  for ang, col in ((-50, "#3E5560"), (-36, "#7E9479"), (-22, mus), (-8, a), (6, "#8C4A3A"), (20, "#F1EADB")))
    fan += '<circle cx="46" cy="278" r="2.6" fill="#4A4038"/>'
    # tape measure (desk, left-centre)
    tape = (f'<rect x="80" y="258" width="28" height="26" rx="6" fill="{mus}"/><circle cx="94" cy="271" r="7" fill="{c["top_shade"]}"/><circle cx="94" cy="271" r="2.4" fill="#4A4038"/>'
            '<rect x="108" y="278" width="34" height="5" fill="#F2D35B"/>'
            + ''.join(f'<path d="M{x} 278 L{x} {281 if x % 8 else 283}" stroke="#4A4038" stroke-width="0.7"/>' for x in range(110, 142, 4)))
    # tablet with concept draft (right)
    tab = ('<g transform="rotate(5 368 258)"><rect x="326" y="226" width="84" height="56" rx="5" fill="#2B303A"/><rect x="330" y="230" width="76" height="48" rx="2" fill="#FFFFFF"/>'
           f'<rect x="330" y="230" width="76" height="9" fill="{ink}"/>'
           '<text x="334" y="236.6" font-family="Inter" font-weight="800" font-size="4.3" fill="#FFFFFF" letter-spacing="0.4">KITCHEN · CONCEPT</text>'
           '<rect x="334" y="242" width="68" height="22" fill="#E7DCCB"/><rect x="334" y="256" width="68" height="8" fill="#B88C5E"/>'
           '<rect x="340" y="246" width="16" height="10" fill="#7E9479"/><rect x="360" y="246" width="16" height="10" fill="#7E9479"/><rect x="384" y="244" width="12" height="12" fill="#F7F1E6" stroke="#C9BBA4" stroke-width="0.6"/>'
           f'<rect x="334" y="267" width="50" height="8" rx="2" fill="{a}"/>'
           '<text x="359" y="272.6" font-family="Inter" font-weight="800" font-size="3.9" fill="#FFFFFF" text-anchor="middle">LABEL: CONCEPT</text></g>')
    mug = (f'<rect x="414" y="262" width="20" height="20" rx="3" fill="{a}"/><path d="M414 266 Q406 272 414 278" stroke="{a}" stroke-width="3" fill="none"/>'
           + _quill(424, 272, 0.4, "#F2EADF", "#F2EADF"))
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{wash}{sign}{board}{whites}{plan}{note}{shelf}{desk}{fan}{tape}{tab}{mug}"""

def _linen_jacket(c):
    o = c["outfit"]; sh = c["outfit_shade"]; t = c["top"]; ts = c["top_shade"]; a = c["accent"]; ink = c["ink"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="ljT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#ljT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      {''.join(f'<path d="M{x} {y} q14 -3 26 1" stroke="{sh}" stroke-width="1.2" fill="none" opacity="0.7"/>' for x, y in ((70, 560), (120, 600), (300, 590), (350, 556), (90, 620), (330, 624)))}
    </g>
    <path d="M168 448 Q220 488 272 448 L266 640 L174 640 Z" fill="{t}"/>
    <path d="M172 450 Q220 486 268 450" stroke="{ts}" stroke-width="5" fill="none"/>
    {''.join(f'<path d="M{x} 480 L{x} 640" stroke="{ts}" stroke-width="1.6" opacity="0.6"/>' for x in range(184, 260, 9))}
    <path d="M166 448 C142 490 150 560 166 640 L196 640 C182 584 180 536 196 500 Z" fill="{o}"/>
    <path d="M274 448 C298 490 290 560 274 640 L244 640 C258 584 260 536 244 500 Z" fill="{o}"/>
    <path d="M166 448 C150 470 146 492 150 512 L180 500 Z M274 448 C290 470 294 492 290 512 L260 500 Z" fill="{sh}"/>
    <path d="M166 448 C142 490 150 560 166 640 M274 448 C298 490 290 560 274 640" stroke="{sh}" stroke-width="3" fill="none"/>
    <path d="M186 456 C182 500 184 560 190 640" stroke="#F2D35B" stroke-width="11" fill="none"/>
    <path d="M254 456 C258 500 256 560 250 640" stroke="#F2D35B" stroke-width="11" fill="none"/>
    {''.join(f'<path d="M{181 + (y-456)*0.02:.1f} {y} L{186 + (y-456)*0.02:.1f} {y}" stroke="#4A4038" stroke-width="1"/>' for y in range(462, 640, 7))}
    {''.join(f'<path d="M{259 - (y-456)*0.02:.1f} {y} L{254 - (y-456)*0.02:.1f} {y}" stroke="#4A4038" stroke-width="1"/>' for y in range(462, 640, 7))}
    <rect x="183" y="452" width="10" height="7" rx="1" fill="#C9CDD3"/>
    <rect x="282" y="532" width="46" height="8" rx="1" fill="{sh}"/>
    <rect x="296" y="508" width="5" height="28" rx="1.5" fill="{a}" transform="rotate(8 298 520)"/>
    <rect x="306" y="516" width="16" height="20" fill="#8C4A3A" stroke="#FFFFFF" stroke-width="1" stroke-dasharray="2 1.5"/>
    <rect x="102" y="520" width="60" height="26" rx="13" fill="{ink}"/>
    <text x="132" y="531" font-family="Inter" font-weight="800" font-size="5.2" fill="#F2EADF" text-anchor="middle" letter-spacing="0.6">QUILLMOOR</text>
    <text x="132" y="541" font-family="Inter" font-weight="800" font-size="6" fill="{t}" text-anchor="middle" letter-spacing="0.8">ANJALI</text>"""

def _silver_curls(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]
    import math
    cap = (f'<path d="M128 280 C114 200 160 140 222 138 C286 140 330 200 314 280 C310 252 302 232 290 220 '
           f'C262 206 180 206 152 220 C140 232 132 252 128 280 Z" fill="{h}"/>')
    rim = [(220 + 98 * math.cos(math.radians(t)), 222 - 86 * math.sin(math.radians(t))) for t in range(-6, 187, 11)]
    bumps = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{(10, 12, 11)[i % 3]}" fill="{h}"/>' for i, (x, y) in enumerate(rim))
    front = [(156 + k * 16, 214 - 12 * math.sin(math.pi * k / 8)) for k in range(9)]
    fringe = ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{h}"/>' for x, y in front)
    curls = [(x, y) for y in range(150, 214, 12) for x in range(146 + (y // 12 % 2) * 8, 298, 16)
             if ((x - 220) / 94) ** 2 + ((y - 214) / 80) ** 2 < 1]
    loops = ''.join(f'<path d="M{x-6} {y} a6 6 0 1 1 6 6" stroke="{(hl, hd)[i % 3 == 0]}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="{(0.75, 0.55)[i % 2]}" transform="rotate({(i * 67) % 360} {x} {y})"/>' for i, (x, y) in enumerate(curls) if i % 4 != 2)
    loops += ''.join(f'<path d="M{x-5:.0f} {y+1:.0f} q5 6 10 0" stroke="{hd}" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.7"/>' for x, y in front[::2])
    sides = (f'<path d="M128 280 C124 262 126 246 134 232 C140 250 142 270 140 292 C134 292 130 288 128 280 Z" fill="{h}"/>'
             f'<path d="M314 280 C318 262 316 246 308 232 C302 250 300 270 302 292 C308 292 312 288 314 280 Z" fill="{h}"/>')
    shine = f'<path d="M180 150 C200 140 236 138 258 146" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.25" stroke-linecap="round"/>'
    return cap + bumps + fringe + sides + loops + shine

def _kingfisher(x, y, k=1.0, body="#1C8C9C", belly="#F28C28"):
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="0" rx="11" ry="7" fill="{body}"/><circle cx="9" cy="-5" r="5.5" fill="{body}"/>'
            f'<path d="M14 -6 L26 -4 L14 -3 Z" fill="#2B2B2B"/><ellipse cx="2" cy="3" rx="8" ry="4" fill="{belly}"/>'
            f'<circle cx="10" cy="-6" r="1.3" fill="#FFFFFF"/><path d="M-10 0 L-20 4 L-10 4 Z" fill="{body}"/></g>')


def _sports_hall(c):
    a = c["accent"]; navy = c["outfit"]; tl = c["teal"]
    glow = '<circle cx="220" cy="230" r="170" fill="#FFFFFF" opacity="0.30"/>'
    # high clerestory windows and painted wall band
    wins = ''.join(f'<rect x="{x}" y="86" width="44" height="22" rx="2" fill="#DCEAF2" stroke="#AFC2CF" stroke-width="2"/><path d="M{x+22} 86 L{x+22} 108" stroke="#AFC2CF" stroke-width="1.5"/>' for x in (138, 258))
    band = f'<rect x="0" y="236" width="{PW}" height="10" fill="{tl}" opacity="0.85"/><rect x="0" y="246" width="{PW}" height="4" fill="{a}" opacity="0.9"/>'
    sign = (f'<rect x="132" y="14" width="176" height="56" rx="28" fill="{navy}"/>' + _kingfisher(162, 42, 1.0, tl, a) +
            '<text x="236" y="40" font-family="Inter" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">KINGFISHER</text>'
            f'<text x="236" y="55" font-family="Inter" font-weight="800" font-size="6.2" fill="{a}" text-anchor="middle" letter-spacing="1.6">BASKETBALL CLUB</text>')
    # tactics whiteboard (top left): half court with Xs and Os and arrows
    tac = ('<rect x="8" y="16" width="118" height="96" rx="4" fill="#FFFFFF" stroke="#8C99A6" stroke-width="3"/>'
           '<rect x="16" y="24" width="102" height="70" fill="#F3E2C4"/>'
           '<path d="M16 24 L118 24 L118 94 L16 94 Z M50 24 L50 54 L84 54 L84 24 M50 54 A17 17 0 0 0 84 54" stroke="#FFFFFF" stroke-width="1.6" fill="none"/>'
           '<path d="M24 24 C24 70 110 70 110 24" stroke="#FFFFFF" stroke-width="1.4" fill="none"/>'
           '<circle cx="67" cy="30" r="3.5" fill="none" stroke="#D9534F" stroke-width="1.4"/>'
           + ''.join(f'<text x="{x}" y="{y}" font-family="Inter" font-weight="800" font-size="8" fill="#1E3A5F" text-anchor="middle">O</text>' for x, y in ((30, 82), (54, 72), (86, 74), (104, 84), (67, 62)))
           + ''.join(f'<text x="{x}" y="{y}" font-family="Inter" font-weight="800" font-size="8" fill="#D9534F" text-anchor="middle">X</text>' for x, y in ((38, 66), (62, 48), (78, 60), (98, 70)))
           + '<path d="M54 68 C60 58 64 52 66 40" stroke="#1E3A5F" stroke-width="1.2" fill="none" stroke-dasharray="2.5 2"/><path d="M63 42 L66 38 L69 43" stroke="#1E3A5F" stroke-width="1.2" fill="none"/>'
           '<text x="67" y="105" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle" letter-spacing="0.6">SAT · PLAY 3 · MOTION</text>'
           '')
    # session plan board (right): phases of one session
    phases = ("WARM-UP", "SKILL DRILL", "SMALL-SIDED", "MATCH DAY", "FILM", "TIME-OUT", "COOL-DOWN")
    plan = ('<rect x="330" y="16" width="102" height="138" rx="4" fill="#FFFFFF" stroke="#8C99A6" stroke-width="3"/>'
            f'<rect x="330" y="16" width="102" height="16" rx="4" fill="{navy}"/>'
            '<text x="381" y="27.5" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">SESSION · TUE 7PM</text>')
    for i, ph in enumerate(phases):
        y = 44 + i * 15
        tick = i < 3
        plan += (f'<rect x="338" y="{y-7}" width="9" height="9" rx="1.5" fill="{"#7FB27A" if tick else "#FFFFFF"}" stroke="#8C99A6" stroke-width="1"/>'
                 + (f'<path d="M340 {y-2.5} L342 {y} L346 {y-5}" stroke="#FFFFFF" stroke-width="1.5" fill="none"/>' if tick else '')
                 + f'<text x="352" y="{y+0.6}" font-family="Inter" font-weight="700" font-size="6.6" fill="#2B3440">{ph}</text>'
                 + f'<text x="426" y="{y+0.6}" font-family="Inter" font-weight="700" font-size="5.4" fill="#7A8592" text-anchor="end">{(10, 15, 20, "", 10, "", 5)[i]}{"" if (10,15,20,"",10,"",5)[i]=="" else "m"}</text>')
    # hoop and backboard (right, mid)
    hoop = ('<rect x="352" y="166" width="74" height="48" rx="3" fill="#FFFFFF" stroke="#8C99A6" stroke-width="2.5"/>'
            f'<rect x="377" y="186" width="24" height="18" fill="none" stroke="{a}" stroke-width="2.5"/>'
            f'<ellipse cx="389" cy="216" rx="16" ry="4" fill="none" stroke="{a}" stroke-width="3"/>'
            + ''.join(f'<path d="M{375 + i*5} 218 L{379 + i*3.4:.1f} 234" stroke="#FFFFFF" stroke-width="1.4"/>' for i in range(7))
            + '<path d="M376 226 L402 226" stroke="#FFFFFF" stroke-width="1.2"/>')
    # safeguarding note (left, under the tactics board)
    note = ('<rect x="14" y="124" width="74" height="34" fill="#F6D86B" transform="rotate(-3 51 141)"/>'
            '<g transform="rotate(-3 51 141)"><text x="51" y="138" font-family="Inter" font-weight="800" font-size="5.6" fill="#2B3440" text-anchor="middle">SAFEGUARDING FIRST</text>'
            '<text x="51" y="148" font-family="Inter" font-weight="700" font-size="4.8" fill="#2B3440" text-anchor="middle">WELFARE OFFICER: ASK</text></g>'
            f'<circle cx="51" cy="125" r="2.4" fill="{a}"/>')
    # ball rack (left, above the bench)
    rack = '<rect x="12" y="214" width="96" height="4" rx="2" fill="#6B7682"/><rect x="12" y="186" width="4" height="30" fill="#6B7682"/><rect x="104" y="186" width="4" height="30" fill="#6B7682"/>'
    for i in range(4):
        x = 26 + i * 23
        rack += (f'<circle cx="{x}" cy="202" r="11" fill="#E07A2E"/>'
                 f'<path d="M{x-11} 202 L{x+11} 202 M{x} 191 L{x} 213" stroke="#3A2416" stroke-width="1.1"/>'
                 f'<path d="M{x-7} 193 Q{x-2} 202 {x-7} 211 M{x+7} 193 Q{x+2} 202 {x+7} 211" stroke="#3A2416" stroke-width="1.1" fill="none"/>')
    # scorer's bench / sideline table (pale sports-floor maple)
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#C99A62"/>'
            + ''.join(f'<path d="M0 {y} L{PW} {y}" stroke="#B5864F" stroke-width="1" opacity="0.6"/>' for y in range(300, 640, 18))
            + f'<rect x="0" y="282" width="{PW}" height="12" fill="#E3BE8A"/><rect x="0" y="294" width="{PW}" height="4" fill="#B98C56"/>')
    # cones and a water bottle (left on bench)
    cones = ''.join(f'<path d="M{x-9} 282 L{x} 262 L{x+9} 282 Z" fill="{col}"/><rect x="{x-11}" y="279" width="22" height="3" rx="1" fill="{col}"/><path d="M{x-4} 272 L{x+4} 272" stroke="#FFFFFF" stroke-width="2" opacity="0.6"/>'
                    for x, col in ((28, a), (50, "#F2C230"), (72, tl)))
    bottle = f'<rect x="92" y="248" width="16" height="34" rx="5" fill="{tl}"/><rect x="95" y="242" width="10" height="8" rx="2" fill="#2B3440"/><rect x="92" y="262" width="16" height="7" fill="#FFFFFF" opacity="0.7"/>'
    # tablet with film consent checklist (right)
    tab = ('<g transform="rotate(-4 372 258)"><rect x="330" y="230" width="84" height="54" rx="5" fill="#2B303A"/><rect x="334" y="234" width="76" height="46" rx="2" fill="#FFFFFF"/>'
           f'<rect x="334" y="234" width="76" height="9" fill="{navy}"/>'
           '<text x="338" y="240.6" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" letter-spacing="0.4">FILM · SAT GAME</text>'
           + ''.join(f'<rect x="338" y="{248 + i*9}" width="6" height="6" rx="1" fill="{"#7FB27A" if i < 2 else "#FFFFFF"}" stroke="#8C99A6" stroke-width="0.6"/>'
                     f'<text x="348" y="{253 + i*9}" font-family="Inter" font-weight="700" font-size="4.6" fill="#2B3440">{t}</text>'
                     for i, t in enumerate(("CLUB POLICY", "CONSENT FORMS", "ADULTS TEAM ONLY")))
           + '</g>')
    whistle_clip = (f'<rect x="300" y="262" width="22" height="20" rx="3" fill="#8C99A6"/><rect x="304" y="258" width="14" height="6" rx="2" fill="#4A5560"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{band}{sign}{tac}{plan}{hoop}{note}{rack}{desk}{cones}{bottle}{tab}"""


def _track_jacket(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["tee"]; ts = c["tee_shade"]; tl = c["teal"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="tjT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#tjT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      <path d="M60 640 C64 560 84 512 112 488" stroke="{a}" stroke-width="9" fill="none"/>
      <path d="M78 640 C82 566 98 522 122 496" stroke="#FFFFFF" stroke-width="4" fill="none"/>
      <path d="M380 640 C376 560 356 512 328 488" stroke="{a}" stroke-width="9" fill="none"/>
      <path d="M362 640 C358 566 342 522 318 496" stroke="#FFFFFF" stroke-width="4" fill="none"/>
    </g>
    <path d="M176 450 Q220 480 264 450 L256 640 L184 640 Z" fill="{t}"/>
    <path d="M180 452 Q220 478 260 452" stroke="{ts}" stroke-width="5" fill="none"/>
    <path d="M168 444 L178 452 C196 500 204 560 206 640 L162 640 C150 580 148 520 160 470 Z" fill="{o}"/>
    <path d="M272 444 L262 452 C244 500 236 560 234 640 L278 640 C290 580 292 520 280 470 Z" fill="{o}"/>
    <path d="M160 432 C168 446 176 452 186 456 L178 470 C166 462 158 450 156 438 Z M280 432 C272 446 264 452 254 456 L262 470 C274 462 282 450 284 438 Z" fill="{sh}"/>
    <path d="M206 640 C204 560 196 500 178 452 M234 640 C236 560 244 500 262 452" stroke="#C9CDD3" stroke-width="3" fill="none" stroke-dasharray="2 1.6"/>
    <rect x="226" y="520" width="7" height="14" rx="2" fill="#C9CDD3"/>
    <path d="M188 452 C196 500 212 540 220 560 C228 540 244 500 252 452" stroke="{tl}" stroke-width="5" fill="none"/>
    <rect x="210" y="556" width="20" height="14" rx="5" fill="#C9CDD3" stroke="#8C99A6" stroke-width="1.5"/>
    <circle cx="226" cy="563" r="4" fill="#8C99A6"/><rect x="204" y="560" width="8" height="6" rx="1.5" fill="#B0B6BE"/>
    <path d="M300 520 L346 520" stroke="{sh}" stroke-width="3"/>
    <g transform="translate(298 528)">
      <rect x="0" y="0" width="58" height="30" rx="5" fill="#FFFFFF"/>
      <rect x="0" y="0" width="58" height="10" rx="5" fill="{tl}"/><rect x="0" y="6" width="58" height="4" fill="{tl}"/>
      <text x="29" y="7.6" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">KINGFISHER</text>
      <text x="29" y="19" font-family="Inter" font-weight="800" font-size="7" fill="{o}" text-anchor="middle" letter-spacing="0.6">ROSA</text>
      <text x="29" y="26.5" font-family="Inter" font-weight="700" font-size="4.6" fill="{a}" text-anchor="middle" letter-spacing="0.6">HEAD COACH</text>
    </g>
    {_kingfisher(122, 540, 0.9, tl, a)}"""


def _curly_puff(c):
    h = c["hair"]; hl = c["hair_light"]; tl = c["teal"]; a = c["accent"]
    import math
    # hair pulled up and back: smooth sides, a wide teal headband, short curls at the hairline
    cap = (f'<path d="M126 290 C112 210 158 150 220 146 C282 150 328 210 314 290 C308 258 298 236 284 222 '
           f'C260 208 180 208 156 222 C142 236 132 258 126 290 Z" fill="{h}"/>')
    waves = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.6"/>' for d in (
        "M146 232 C150 214 160 200 176 192", "M294 232 C290 214 280 200 264 192", "M136 268 C136 252 140 240 148 230", "M304 268 C304 252 300 240 292 230"))
    band = (f'<path d="M142 196 C172 168 268 168 298 196 L292 212 C262 188 178 188 148 212 Z" fill="{tl}"/>'
            f'<path d="M146 204 C176 180 264 180 294 204" stroke="{a}" stroke-width="2.6" fill="none"/>')
    baby = ''.join(f'<path d="M{x} 214 q3 6 -1 10" stroke="{h}" stroke-width="2.4" fill="none" stroke-linecap="round"/>' for x in (164, 178, 262, 276))
    return cap + waves + band + baby

def _curly_puff_back(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]; tl = c["teal"]
    import math
    cx, cy = 230, 128
    bumps = ''.join(f'<circle cx="{cx + 46*math.cos(math.radians(t)):.0f}" cy="{cy + 38*math.sin(math.radians(t)):.0f}" r="{(14, 16, 13)[i % 3]}" fill="{h}"/>' for i, t in enumerate(range(0, 360, 24)))
    core = f'<ellipse cx="{cx}" cy="{cy}" rx="48" ry="40" fill="{h}"/>'
    curls = ''.join(f'<path d="M{x-5} {y} a5 5 0 1 1 5 5" stroke="{(hl, hd)[i % 2]}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity="0.7" transform="rotate({(i*53) % 360} {x} {y})"/>'
                    for i, (x, y) in enumerate((x, y) for y in range(100, 162, 11) for x in range(192 + (y // 11 % 2) * 6, 272, 13)
                                               if ((x - cx) / 50) ** 2 + ((y - cy) / 42) ** 2 < 1))
    tie = f'<ellipse cx="{cx-4}" cy="{cy+36}" rx="18" ry="6" fill="{tl}"/>'
    return bumps + core + curls + tie



def _linnet(x, y, k=1.0, body="#8A6448", breast="#D9534F"):
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="0" rx="11" ry="7.5" fill="{body}"/><circle cx="9" cy="-6" r="5.5" fill="#9C8A7A"/>'
            f'<ellipse cx="4" cy="1" rx="6.5" ry="4.5" fill="{breast}"/><circle cx="10" cy="-9" r="2.2" fill="{breast}"/>'
            f'<path d="M14 -7 L19 -5.5 L14 -4.5 Z" fill="#5A4A3E"/><circle cx="10.5" cy="-6.5" r="1.1" fill="#1A1410"/>'
            f'<path d="M-9 -1 L-21 3 L-10 4 Z" fill="#5E4330"/><path d="M-5 -3 Q0 -6 5 -3" stroke="#F4EFE4" stroke-width="1.2" fill="none"/></g>')


def _bakehouse(c):
    a = c["accent"]; g = c["green"]; nv = c["stripe"]
    glow = '<circle cx="220" cy="230" r="170" fill="#FFF6E6" opacity="0.45"/>'
    # cream metro tiles
    tiles = ''.join(f'<path d="M0 {y} L{PW} {y}" stroke="#E6D6BE" stroke-width="1.2"/>' for y in range(14, 282, 14))
    tiles += ''.join(f'<path d="M{x + (r % 2) * 14} {14 + r*14} L{x + (r % 2) * 14} {28 + r*14}" stroke="#E6D6BE" stroke-width="1.2"/>' for r in range(19) for x in range(0, PW, 28))
    sign = (f'<rect x="132" y="14" width="176" height="56" rx="8" fill="{g}"/><rect x="136" y="18" width="168" height="48" rx="6" fill="none" stroke="#E9C46A" stroke-width="1.4"/>'
            + _linnet(162, 44, 1.0) +
            '<text x="240" y="41" font-family="Inter" font-weight="800" font-size="13" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">LINNET</text>'
            '<text x="240" y="56" font-family="Inter" font-weight="800" font-size="7" fill="#E9C46A" text-anchor="middle" letter-spacing="2.4">BAKEHOUSE</text>')
    # chalkboard winter menu (top left)
    chalk = ('<rect x="8" y="16" width="118" height="100" rx="4" fill="#8A6038"/><rect x="13" y="21" width="108" height="90" rx="2" fill="#2B3330"/>'
             '<text x="67" y="35" font-family="Inter" font-weight="800" font-size="8.4" fill="#F4EFE4" text-anchor="middle" letter-spacing="1">WINTER MENU</text>'
             '<path d="M30 40 L104 40" stroke="#E9C46A" stroke-width="1" stroke-dasharray="3 2"/>'
             '<text x="67" y="52" font-family="Inter" font-weight="700" font-size="5.6" fill="#E9C46A" text-anchor="middle">SPICED PEAR &amp; ALMOND</text>'
             '<text x="67" y="60" font-family="Inter" font-weight="700" font-size="5.6" fill="#E9C46A" text-anchor="middle">TART</text>'
             + ''.join(f'<text x="22" y="{74 + i*10}" font-family="Inter" font-weight="600" font-size="5.6" fill="#F4EFE4">{t}</text>' for i, t in enumerate(("Mince pies", "Sourdough loaf", "Ginger biscuits")))
             + '<text x="112" y="104" font-family="Inter" font-weight="700" font-size="4.4" fill="#C9C2B4" text-anchor="end">ASK US ABOUT ALLERGENS</text>')
    # order spike with the choir ticket (left, middle)
    spike = ('<rect x="40" y="128" width="3" height="58" fill="#8C939A"/><rect x="26" y="184" width="32" height="6" rx="2" fill="#5A6068"/>'
             '<g transform="rotate(-4 50 150)"><rect x="12" y="130" width="74" height="44" fill="#FFFFFF" stroke="#D9D0BE" stroke-width="1"/>'
             f'<rect x="12" y="130" width="74" height="9" fill="{a}"/>'
             '<text x="49" y="136.8" font-family="Inter" font-weight="800" font-size="5.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">ORDER · CHOIR</text>'
             '<text x="49" y="152" font-family="Inter" font-weight="800" font-size="8.4" fill="#2B3440" text-anchor="middle">120</text>'
             '<text x="49" y="160" font-family="Inter" font-weight="700" font-size="5.4" fill="#2B3440" text-anchor="middle">MINCE PIES</text>'
             '<text x="49" y="169" font-family="Inter" font-weight="600" font-size="4.4" fill="#7A8592" text-anchor="middle">CAROL CONCERT</text></g>'
             '<circle cx="41.5" cy="141" r="2" fill="#5A6068"/>')
    # recipe card method (top right)
    steps = ("WEIGH", "MIX", "REST", "PROVE", "SHAPE", "GLAZE", "SLICE")
    card = ('<g transform="rotate(2 381 86)"><rect x="330" y="16" width="102" height="140" rx="3" fill="#FFFDF7" stroke="#D9C8A8" stroke-width="2"/>'
            f'<path d="M330 34 L432 34" stroke="{a}" stroke-width="1.4"/>'
            + ''.join(f'<path d="M334 {y} L428 {y}" stroke="#BFD3E6" stroke-width="0.7"/>' for y in range(46, 152, 15))
            + f'<text x="381" y="28" font-family="Inter" font-weight="800" font-size="7" fill="{nv}" text-anchor="middle" letter-spacing="1.2">METHOD</text>')
    for i, st in enumerate(steps):
        y = 50 + i * 15
        card += (f'<circle cx="342" cy="{y-2.4}" r="4.6" fill="{a if i < 3 else "#FFFFFF"}" stroke="{a}" stroke-width="1"/>'
                 f'<text x="342" y="{y}" font-family="Inter" font-weight="800" font-size="5.2" fill="{"#FFFFFF" if i < 3 else a}" text-anchor="middle">{i+1}</text>'
                 f'<text x="352" y="{y+0.4}" font-family="Inter" font-weight="700" font-size="6.8" fill="#2B3440">{st}</text>')
    card += '</g><circle cx="381" cy="18" r="3" fill="#C8553D"/>'
    # bread rack shelves (right, middle)
    rack = '<rect x="348" y="168" width="4" height="114" fill="#7A5A3A"/><rect x="428" y="168" width="4" height="114" fill="#7A5A3A"/>'
    for j, y in enumerate((200, 240)):
        rack += f'<rect x="346" y="{y}" width="88" height="5" rx="1" fill="#9C744A"/>'
        for i in range(3):
            x = 364 + i * 27
            if j == 0:
                rack += (f'<ellipse cx="{x}" cy="{y-9}" rx="12" ry="9" fill="#C98A48"/><path d="M{x-7} {y-13} L{x-3} {y-7} M{x-1} {y-15} L{x+3} {y-8} M{x+5} {y-14} L{x+8} {y-9}" stroke="#F2D8A8" stroke-width="1.6"/>')
            else:
                rack += (f'<rect x="{x-12}" y="{y-16}" width="24" height="16" rx="7" fill="#B8783C"/><path d="M{x-8} {y-12} Q{x} {y-17} {x+8} {y-12}" stroke="#E8C48A" stroke-width="1.6" fill="none"/>')
    # wooden counter dusted with flour
    desk = (f'<rect x="0" y="282" width="{PW}" height="358" fill="#B98A5A"/>'
            + ''.join(f'<path d="M0 {y} C120 {y+4} 300 {y-4} {PW} {y}" stroke="#A77848" stroke-width="1.2" fill="none" opacity="0.7"/>' for y in range(300, 640, 20))
            + f'<rect x="0" y="282" width="{PW}" height="12" fill="#D4A874"/><rect x="0" y="294" width="{PW}" height="4" fill="#9C6E40"/>'
            + '<ellipse cx="60" cy="300" rx="40" ry="5" fill="#FFFFFF" opacity="0.35"/><ellipse cx="400" cy="304" rx="26" ry="4" fill="#FFFFFF" opacity="0.3"/>')
    # allergen folder (left of counter)
    folder = ('<g transform="rotate(-5 36 264)"><rect x="6" y="244" width="62" height="38" rx="3" fill="#2F4B73"/><rect x="10" y="250" width="54" height="20" rx="2" fill="#FFFFFF"/>'
              '<text x="37" y="258" font-family="Inter" font-weight="800" font-size="5.6" fill="#2F4B73" text-anchor="middle">14 ALLERGENS</text>'
              '<text x="37" y="266" font-family="Inter" font-weight="700" font-size="4.4" fill="#C8553D" text-anchor="middle">CHECK THE LABEL</text></g>')
    # two mince pies on a small tray
    pies = '<rect x="72" y="274" width="34" height="8" rx="2" fill="#8C939A"/>'
    for i in range(2):
        x = 81 + i * 16
        pies += (f'<ellipse cx="{x}" cy="272" rx="7" ry="4.2" fill="#D9A25E"/><path d="M{x} 268 l1.2 2.4 2.6 .3 -1.9 1.8 .5 2.6 -2.4 -1.3 -2.4 1.3 .5 -2.6 -1.9 -1.8 2.6 -.3 Z" fill="#F2D8A8"/>')
    # digital scales (right of counter)
    scales = ('<rect x="338" y="262" width="46" height="20" rx="4" fill="#D9DEE3"/><rect x="341" y="258" width="40" height="6" rx="2" fill="#B9C1C8"/>'
              '<rect x="343" y="268" width="28" height="10" rx="1.5" fill="#2B3440"/><text x="369" y="276" font-family="Inter" font-weight="700" font-size="7" fill="#7FE0A0" text-anchor="end">500 g</text>'
              '<circle cx="377" cy="273" r="2.6" fill="#8C99A6"/>')
    # labelled bagged loaf
    loaf = ('<path d="M392 282 L390 246 Q392 240 398 240 L428 240 Q434 240 436 246 L434 282 Z" fill="#E8D7B6"/>'
            '<path d="M393 246 L433 246" stroke="#CDB894" stroke-width="2" stroke-dasharray="3 2"/>'
            '<rect x="395" y="253" width="36" height="22" rx="1.5" fill="#FFFFFF"/>'
            '<text x="413" y="259.5" font-family="Inter" font-weight="800" font-size="4.2" fill="#2B3440" text-anchor="middle">SOURDOUGH</text>'
            '<text x="413" y="265.5" font-family="Inter" font-weight="600" font-size="3.2" fill="#2B3440" text-anchor="middle"><tspan font-weight="800">WHEAT</tspan> flour,</text>'
            '<text x="413" y="270.5" font-family="Inter" font-weight="600" font-size="3.2" fill="#2B3440" text-anchor="middle">water, salt</text>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{tiles}{glow}{sign}{chalk}{spike}{card}{rack}{desk}{scales}{pies}{folder}{loaf}"""


def _baker_apron(c):
    o = c["outfit"]; sh = c["outfit_shade"]; ap = c["apron"]; aps = c["apron_shade"]; st = c["stripe"]; a = c["accent"]; g = c["green"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    bib = "M152 492 L288 492 L298 640 L142 640 Z"
    stripes = ''.join(f'<rect x="{x}" y="480" width="5" height="170" fill="{st}" opacity="0.85"/>' for x in range(150, 296, 14))
    flour = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#FFFFFF" opacity="0.55"/>' for x, y, rx, ry in ((182, 600, 16, 7), (256, 566, 10, 5), (214, 626, 12, 5)))
    return f"""
    <defs><clipPath id="baT"><path d="{torso}"/></clipPath><clipPath id="baB"><path d="{bib}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#baT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      <path d="M40 600 C70 590 100 592 118 604 L118 620 C96 608 68 608 40 618 Z M400 600 C370 590 340 592 322 604 L322 620 C344 608 372 608 400 618 Z" fill="{sh}"/>
    </g>
    <path d="M172 446 L196 472 L220 462 L244 472 L268 446 L256 442 L220 456 L184 442 Z" fill="{sh}"/>
    <path d="M196 450 Q220 470 244 450 Z" fill="{c["skin_shade"]}"/>
    <circle cx="220" cy="476" r="2.6" fill="#E9E2D4"/>
    <path d="M168 452 C162 468 156 482 154 494 M272 452 C278 468 284 482 286 494" stroke="{st}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="{bib}" fill="{ap}"/>
    <g clip-path="url(#baB)">{stripes}</g>
    <path d="M152 492 L288 492" stroke="{aps}" stroke-width="3"/>
    <rect x="232" y="512" width="44" height="34" rx="3" fill="{ap}" stroke="{aps}" stroke-width="1.6"/>
    <rect x="240" y="500" width="6" height="22" rx="2" fill="#8C99A6"/><rect x="241.5" y="496" width="3" height="6" fill="#5A6068"/>
    <rect x="252" y="502" width="5" height="20" rx="1" fill="{a}"/>
    <rect x="164" y="516" width="50" height="26" rx="4" fill="{g}"/>
    {_linnet(178, 528, 0.55)}
    <text x="200" y="527" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.4">LINNET</text>
    <text x="200" y="536" font-family="Inter" font-weight="800" font-size="6" fill="#E9C46A" text-anchor="middle" letter-spacing="0.8">ADE</text>
    {flour}"""


def _flat_cap(c):
    cp = c["cap"]; cs = c["cap_shade"]; cl = c["cap_light"]; h = c["hair"]
    # close-cropped hair at the sides under a herringbone flat cap
    side = (f'<path d="M126 300 C120 276 122 254 132 236 L150 236 C142 256 140 278 142 300 C136 306 130 306 126 300 Z" fill="{h}"/>')
    crown = "M124 244 C118 188 158 150 222 148 C290 150 326 192 318 244 C290 230 160 230 124 244 Z"
    herring = ''.join(f'<path d="M{x} 150 l6 8 l-6 8 l6 8 l-6 8 l6 8 l-6 8 l6 8 l-6 8 l6 8 l-6 8" stroke="{cl}" stroke-width="1.1" fill="none" opacity="0.55"/>' for x in range(126, 320, 10))
    peak = "M138 236 C170 224 270 224 302 236 C306 246 300 254 290 256 C250 246 190 246 150 256 C140 254 134 246 138 236 Z"
    return (side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'
            f'<path d="M140 250 C176 262 264 262 300 250 L300 244 L140 244 Z" fill="{c["skin_shade"]}" opacity="0.5"/>'
            f'<defs><clipPath id="fcC"><path d="{crown}"/></clipPath></defs>'
            f'<path d="{crown}" fill="{cp}"/><g clip-path="url(#fcC)">{herring}'
            f'<path d="M262 154 C292 170 312 200 314 240 L290 236 C290 204 280 178 262 154 Z" fill="{cs}" opacity="0.45"/></g>'
            f'<path d="M150 170 C176 154 214 150 246 154" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.18" stroke-linecap="round"/>'
            f'<path d="{peak}" fill="{cs}"/><path d="M146 240 C180 230 260 230 294 240" stroke="{cl}" stroke-width="1.4" fill="none" opacity="0.6"/>'
            f'<path d="M220 150 L220 232" stroke="{cs}" stroke-width="1.5" opacity="0.6"/>')

def _lark(x, y, k=1.0, body="#9C7A55", belly="#F4E6CC"):
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<ellipse cx="0" cy="0" rx="11" ry="7" fill="{body}"/><ellipse cx="3" cy="2" rx="6.5" ry="4" fill="{belly}"/>'
            f'<circle cx="9" cy="-6" r="5" fill="{body}"/><path d="M6 -10 L9 -16 L11 -10 Z" fill="{body}"/>'
            f'<path d="M13.5 -6.5 L19 -5.5 L13.5 -4 Z" fill="#5A4A3E"/><circle cx="10" cy="-6.5" r="1.1" fill="#1A1410"/>'
            f'<path d="M-9 -1 L-21 2 L-10 4 Z" fill="#6E5438"/><path d="M-6 -2 Q0 -6 6 -2" stroke="#6E5438" stroke-width="1.2" fill="none"/></g>')


def _group_corner(c):
    a = c["accent"]; lv = c["lanyard"]; sea = c["sea"]; sand = c["sand"]; g = c["outfit"]
    glow = '<circle cx="220" cy="236" r="170" fill="#FFFFFF" opacity="0.4"/>'
    # phonics sound frieze along the top
    graphemes = ("ai", "ee", "igh", "oa", "oo", "ar", "or", "ur", "ow", "oi", "ear", "air")
    cols = ("#F2B33D", "#7FC4A4", "#E98B9A", "#8DB6E8", "#C7A6E8", "#F2B33D", "#7FC4A4", "#E98B9A", "#8DB6E8", "#C7A6E8", "#F2B33D", "#7FC4A4")
    frieze = '<rect x="0" y="0" width="440" height="22" fill="#FFFFFF" opacity="0.55"/>'
    for i, (gph, col) in enumerate(zip(graphemes, cols)):
        x = 4 + i * 36.3
        frieze += (f'<rect x="{x:.1f}" y="3" width="32" height="16" rx="3" fill="{col}"/>'
                   f'<text x="{x+16:.1f}" y="15" font-family="Inter" font-weight="800" font-size="9" fill="#2B3440" text-anchor="middle">{gph}</text>')
    # school sign
    sign = (f'<rect x="136" y="30" width="168" height="50" rx="8" fill="{lv}"/><rect x="140" y="34" width="160" height="42" rx="6" fill="none" stroke="{a}" stroke-width="1.4"/>'
            + _lark(164, 57, 1.0, body="#E8D2A8", belly="#FFFFFF") +
            '<text x="238" y="53" font-family="Inter" font-weight="800" font-size="10.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">LARKWHISTLE</text>'
            f'<text x="238" y="67" font-family="Inter" font-weight="800" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="0.9">YEAR 3 · READING CORNER</text>')
    # window onto dunes, marram grass and the sea (top left)
    win = ('<rect x="8" y="32" width="112" height="96" rx="4" fill="#FFFFFF"/>'
           '<defs><clipPath id="gcW"><rect x="13" y="37" width="102" height="86" rx="2"/></clipPath></defs>'
           '<g clip-path="url(#gcW)"><rect x="13" y="37" width="102" height="86" fill="#CDE8F5"/>'
           '<circle cx="96" cy="54" r="8" fill="#FFE7A0"/>'
           f'<rect x="13" y="78" width="102" height="18" fill="{sea}"/><path d="M13 84 Q30 81 46 84 T80 84 T115 84" stroke="#FFFFFF" stroke-width="1.2" fill="none" opacity="0.7"/>'
           f'<path d="M13 98 Q40 86 64 96 Q90 88 115 98 L115 123 L13 123 Z" fill="{sand}"/>'
           + ''.join(f'<path d="M{x} 112 Q{x-3} 102 {x-6} 96 M{x} 112 Q{x+1} 101 {x+3} 94 M{x} 112 Q{x+4} 104 {x+9} 99" stroke="#8FA35A" stroke-width="1.4" fill="none" stroke-linecap="round"/>' for x in (24, 44, 70, 96))
           + '<path d="M50 52 q4 -4 8 0 q4 -4 8 0" stroke="#5A6470" stroke-width="1.3" fill="none"/></g>'
           '<path d="M64 37 L64 123 M13 80 L115 80" stroke="#FFFFFF" stroke-width="4"/>')
    # visual timetable strip (right)
    slots = (("READ", "#8DB6E8"), ("WRITE", "#F2B33D"), ("MATHS", "#7FC4A4"), ("LUNCH", "#E98B9A"), ("ART", "#C7A6E8"))
    tt = ('<rect x="342" y="30" width="90" height="150" rx="5" fill="#FFFFFF" stroke="#BFD0D6" stroke-width="1.5"/>'
          f'<text x="387" y="43" font-family="Inter" font-weight="800" font-size="6.6" fill="{lv}" text-anchor="middle" letter-spacing="1">TODAY</text>')
    for i, (t, col) in enumerate(slots):
        y = 50 + i * 25
        tt += f'<rect x="348" y="{y}" width="78" height="21" rx="3" fill="{col}" opacity="{1 if i else 1}"/>'
        tt += f'<rect x="351" y="{y+3}" width="15" height="15" rx="2" fill="#FFFFFF"/>'
        ic = ''
        if t == "READ":
            ic = f'<path d="M353 {y+7} L358.5 {y+9} L364 {y+7} L364 {y+16} L358.5 {y+17.5} L353 {y+16} Z M358.5 {y+9} L358.5 {y+17.5}" fill="none" stroke="#2B3440" stroke-width="1.1"/>'
        elif t == "WRITE":
            ic = f'<path d="M354 {y+16} L362 {y+6} L364 {y+8} L356 {y+17.5} Z" fill="#2B3440"/>'
        elif t == "MATHS":
            ic = f'<path d="M355 {y+10.5} L362 {y+10.5} M358.5 {y+7} L358.5 {y+14}" stroke="#2B3440" stroke-width="1.6"/>'
        elif t == "LUNCH":
            ic = f'<circle cx="358.5" cy="{y+11}" r="4.6" fill="#E35D5D"/><path d="M358.5 {y+6.5} Q360 {y+4} 362 {y+4.5}" stroke="#5E8C3A" stroke-width="1.2" fill="none"/>'
        else:
            ic = f'<circle cx="356" cy="{y+9}" r="2" fill="#E35D5D"/><circle cx="361" cy="{y+9}" r="2" fill="#3D7CC9"/><circle cx="358.5" cy="{y+14}" r="2" fill="#F2B33D"/>'
        tt += ic + f'<text x="396" y="{y+13.6}" font-family="Inter" font-weight="800" font-size="6.6" fill="#2B3440" text-anchor="middle">{t}</text>'
    tt += f'<path d="M344 {50+0*25+10} L338 {50+0*25+10}" stroke="{a}" stroke-width="3" stroke-linecap="round"/>'
    # book-band boxes on a low shelf (left middle)
    shelf = '<rect x="6" y="184" width="118" height="6" rx="1" fill="#C9A273"/>'
    bands = ("#E35D5D", "#F2B33D", "#7FC4A4", "#8DB6E8")
    for i, col in enumerate(bands):
        x = 10 + i * 28
        shelf += (f'<rect x="{x}" y="158" width="24" height="26" rx="2" fill="{col}"/>'
                  + ''.join(f'<rect x="{x+3+j*5}" y="{150 - (j % 2) * 3}" width="4" height="10" fill="#FFFFFF" stroke="#BFC7CE" stroke-width="0.6"/>' for j in range(4)))
    shelf += '<text x="65" y="200" font-family="Inter" font-weight="800" font-size="5.6" fill="#5D6872" text-anchor="middle" letter-spacing="1">BOOK BANDS</text>'
    # word washing line on the right
    line = '<path d="M332 196 Q386 206 440 196" stroke="#8C99A6" stroke-width="1.2" fill="none"/>'
    for i, w in enumerate(("harbour", "dune", "gull")):
        x = 340 + i * 33
        line += (f'<rect x="{x}" y="{202 + (i % 2) * 2}" width="30" height="16" rx="2" fill="#FFFFFF" stroke="#D5DCE2" stroke-width="1" transform="rotate({(-4, 3, -2)[i]} {x+15} 210)"/>'
                 f'<rect x="{x+13}" y="{198 + (i % 2) * 2}" width="4" height="7" fill="{a}"/>'
                 f'<text x="{x+15}" y="{214 + (i % 2) * 2}" font-family="Inter" font-weight="700" font-size="5.6" fill="#2B3440" text-anchor="middle">{w}</text>')
    # kidney table
    desk = (f'<path d="M-10 282 Q220 262 450 282 L450 640 L-10 640 Z" fill="#E3C28E"/>'
            f'<path d="M-10 282 Q220 262 450 282" stroke="#C9A273" stroke-width="8" fill="none"/>'
            + ''.join(f'<path d="M0 {y} Q220 {y-14} 440 {y}" stroke="#D4B07C" stroke-width="1.2" fill="none" opacity="0.7"/>' for y in range(304, 640, 22)))
    # mini whiteboard and pen (left of table)
    board = ('<g transform="rotate(-6 46 260)"><rect x="12" y="240" width="70" height="44" rx="3" fill="#FFFFFF" stroke="#3D5A8C" stroke-width="3"/>'
             '<text x="47" y="258" font-family="Inter" font-weight="700" font-size="9" fill="#2F6FB0" text-anchor="middle">ship</text>'
             '<text x="47" y="273" font-family="Inter" font-weight="700" font-size="9" fill="#2F6FB0" text-anchor="middle">shell</text></g>'
             '<rect x="86" y="268" width="24" height="5" rx="2" fill="#2F6FB0" transform="rotate(-20 98 270)"/>')
    # sand timer and a reading book (right of table)
    right = ('<path d="M344 248 L366 248 L356 262 L366 276 L344 276 L354 262 Z" fill="#DCEAF0" stroke="#8C99A6" stroke-width="1.4"/>'
             f'<path d="M348 272 L362 272 L355 266 Z" fill="{sand}"/><path d="M350 252 L360 252 L355 258 Z" fill="{sand}"/>'
             '<rect x="340" y="244" width="30" height="4" rx="1" fill="#9C744A"/><rect x="340" y="276" width="30" height="4" rx="1" fill="#9C744A"/>'
             f'<g transform="rotate(5 405 264)"><rect x="378" y="246" width="54" height="34" rx="2" fill="{g}"/><rect x="381" y="249" width="48" height="28" rx="1" fill="#FFFFFF" opacity="0.92"/>'
             f'<circle cx="394" cy="263" r="6" fill="{sea}"/><path d="M388 266 Q394 260 400 266" stroke="#FFFFFF" stroke-width="1.2" fill="none"/>'
             '<text x="414" y="261" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle">THE</text>'
             '<text x="414" y="268" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle">GULL</text></g>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{frieze}{sign}{win}{tt}{shelf}{line}{desk}{board}{right}"""


def _vneck_lanyard_cards(c):
    o = c["outfit"]; sh = c["outfit_shade"]; sr = c["shirt"]; ck = c["shirt_check"]; lv = c["lanyard"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    vneck = "M176 446 L220 528 L264 446 Z"
    checks = (''.join(f'<path d="M{x} 440 L{x} 540" stroke="{ck}" stroke-width="2" opacity="0.55"/>' for x in range(176, 266, 8))
              + ''.join(f'<path d="M170 {y} L270 {y}" stroke="{ck}" stroke-width="2" opacity="0.55"/>' for y in range(444, 540, 8)))
    # fanned laminated prompt cards behind the badge, on a ring clip
    cards = ''
    for i, (col, ang) in enumerate((("#7FC4A4", -30), ("#E98B9A", -15), ("#8DB6E8", 15), (a, 30))):
        cards += (f'<g transform="rotate({ang} 220 640)"><rect x="190" y="560" width="60" height="44" rx="4" fill="{col}" stroke="#FFFFFF" stroke-width="1.6"/>'
                  f'<rect x="196" y="568" width="30" height="3" rx="1.5" fill="#FFFFFF" opacity="0.8"/><rect x="196" y="575" width="40" height="2.5" rx="1.2" fill="#FFFFFF" opacity="0.6"/></g>')
    return f"""
    <defs><clipPath id="vlT"><path d="{torso}"/></clipPath><clipPath id="vlV"><path d="{vneck}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#vlT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      <rect x="34" y="624" width="372" height="16" fill="{sh}"/>
      {''.join(f'<path d="M{x} 626 L{x} 640" stroke="{o}" stroke-width="2" opacity="0.6"/>' for x in range(40, 406, 7))}
    </g>
    <path d="{vneck}" fill="{sr}"/>
    <g clip-path="url(#vlV)">{checks}</g>
    <path d="M190 448 Q220 486 250 448 Z" fill="{c["skin_shade"]}"/>
    <path d="M178 444 L200 476 L212 462 L192 440 Z M262 444 L240 476 L228 462 L248 440 Z" fill="{sr}" stroke="{ck}" stroke-width="1.6" stroke-linejoin="round"/>
    <path d="M172 444 L220 532 L268 444" stroke="{sh}" stroke-width="9" fill="none" stroke-linejoin="round"/>
    <path d="M198 468 C196 506 204 534 214 556 M242 468 C244 506 236 534 226 556" stroke="{lv}" stroke-width="5" fill="none"/>
    <circle cx="220" cy="558" r="5" fill="none" stroke="#B9C1C8" stroke-width="2.4"/>
    {cards}
    <rect x="186" y="566" width="68" height="50" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="186" y="566" width="68" height="12" rx="5" fill="{lv}"/><rect x="186" y="572" width="68" height="6" fill="{lv}"/>
    <text x="220" y="575" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">LARKWHISTLE</text>
    <circle cx="202" cy="593" r="9" fill="{c["skin"]}"/><path d="M193 591 C194 581 210 581 211 591 C206 586 198 586 193 591 Z" fill="{c["hair"]}"/>
    <text x="234" y="593" font-family="Inter" font-weight="800" font-size="7.6" fill="#2B3440" text-anchor="middle">SAM</text>
    <text x="234" y="602" font-family="Inter" font-weight="700" font-size="3.5" fill="#5D6872" text-anchor="middle">TEACHING ASSISTANT</text>
    <rect x="192" y="608" width="56" height="3" rx="1.5" fill="{a}"/>"""


def _curtain_fringe(c):
    h = c["hair"]; hl = c["hair_light"]
    # short neat sides, fuller top with a centre parting and curtains falling to each brow
    sides = (f'<path d="M126 284 C116 256 116 222 132 198 C158 204 148 258 140 284 Z M314 284 C324 256 324 222 308 198 C282 204 292 258 300 284 Z" fill="{h}"/>')
    top = (f'<path d="M128 240 C118 180 162 134 222 132 C282 134 326 180 312 240 C304 222 292 210 280 204 '
           f'C270 218 254 230 240 234 C232 222 226 208 222 196 C218 208 212 222 204 234 C188 230 172 218 162 204 C150 210 136 222 128 240 Z" fill="{h}"/>')
    strands = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.75"/>' for d in (
        "M220 150 C208 172 190 192 168 206", "M220 150 C232 172 250 192 272 206", "M198 152 C180 164 162 184 150 206",
        "M242 152 C260 164 278 184 290 206", "M218 168 C214 190 208 212 200 228", "M222 168 C226 190 232 212 240 228"))
    part = f'<path d="M222 150 L222 192" stroke="{c["skin_shade"]}" stroke-width="2" opacity="0.5" stroke-linecap="round"/>'
    patch = f'<circle cx="150" cy="212" r="10" fill="{h}"/><circle cx="290" cy="212" r="10" fill="{h}"/>'
    return sides + patch + top + strands + part


def _crossroads_studio(c):
    a = c["accent"]; ck = c["cork"]; st = c["stripe"]; o = c["outfit"]
    glow = '<circle cx="220" cy="240" r="176" fill="#FFFFFF" opacity="0.10"/>'
    # window onto a river viaduct with a train crossing (top left)
    win = ('<rect x="8" y="26" width="116" height="112" rx="4" fill="#E9E2D3"/>'
           '<defs><clipPath id="ccW"><rect x="14" y="32" width="104" height="100" rx="2"/></clipPath></defs>'
           '<g clip-path="url(#ccW)"><rect x="14" y="32" width="104" height="100" fill="#F6C9A0"/>'
           '<rect x="14" y="32" width="104" height="40" fill="#F3B48A"/><circle cx="38" cy="66" r="10" fill="#FFE2B0"/>'
           '<path d="M14 92 L30 80 L44 90 L62 74 L80 88 L98 78 L118 90 L118 132 L14 132 Z" fill="#7C8F8A" opacity="0.6"/>'
           '<rect x="14" y="118" width="104" height="14" fill="#5E8FA3"/>'
           '<rect x="14" y="94" width="104" height="5" fill="#8A5A44"/>'
           + ''.join(f'<path d="M{x} 132 L{x} 108 Q{x+9} 99 {x+18} 108 L{x+18} 132" fill="none" stroke="#8A5A44" stroke-width="4"/>' for x in (12, 36, 60, 84, 108))
           + f'<rect x="40" y="84" width="46" height="10" rx="3" fill="{st}"/><rect x="86" y="86" width="20" height="8" rx="2" fill="{st}"/>'
           + ''.join(f'<rect x="{x}" y="86" width="6" height="4" fill="#FFE2B0"/>' for x in (44, 53, 62, 71, 90, 98))
           + '</g><path d="M66 32 L66 132" stroke="#E9E2D3" stroke-width="4"/>'
           '<rect x="4" y="136" width="124" height="7" rx="2" fill="#D8CDB8"/>'
           f'<path d="M20 136 Q14 126 22 120 Q30 126 26 136 Z M30 136 Q30 122 40 118 Q42 130 34 136 Z" fill="#7FB27A"/><rect x="18" y="128" width="22" height="9" rx="2" fill="{a}"/>')
    # signpost with four arrows (centre top, visible above the head)
    post = (f'<rect x="216" y="18" width="8" height="112" fill="#8A5A44"/>'
            f'<path d="M226 26 L300 26 L310 35 L300 44 L226 44 Z" fill="{a}"/><text x="264" y="39" font-family="Inter" font-weight="800" font-size="8.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">DATA</text>'
            f'<path d="M214 50 L132 50 L122 59 L132 68 L214 68 Z" fill="#F2C94C"/><text x="170" y="63" font-family="Inter" font-weight="800" font-size="8.4" fill="#2B3440" text-anchor="middle" letter-spacing="1">DESIGN</text>'
            f'<path d="M226 74 L306 74 L316 83 L306 92 L226 92 Z" fill="#7FC4A4"/><text x="268" y="87" font-family="Inter" font-weight="800" font-size="8.4" fill="#1D3B35" text-anchor="middle" letter-spacing="1">CARE</text>'
            f'<path d="M214 98 L140 98 L130 107 L140 116 L214 116 Z" fill="#E9E2D3"/><text x="176" y="111" font-family="Inter" font-weight="800" font-size="8" fill="#2B3440" text-anchor="middle" letter-spacing="1">OPERATIONS</text>')
    # skills-map corkboard with cards joined by string (top right)
    board = (f'<rect x="326" y="26" width="108" height="150" rx="4" fill="#8A5A44"/><rect x="331" y="31" width="98" height="140" rx="2" fill="{ck}"/>'
             '<text x="380" y="45" font-family="Inter" font-weight="800" font-size="6.8" fill="#3A2A1E" text-anchor="middle" letter-spacing="1.2">MY SKILLS MAP</text>')
    cards = ((338, 54, "#FFFFFF", "SCHEDULING"), (384, 64, "#FFE7A0", "TRAINING"), (342, 98, "#CDE8F5", "STOCK"),
             (386, 110, "#FFFFFF", "CUSTOMERS"), (346, 142, "#F7D3C4", "RECORDS"))
    pins = [(x + 20, y + 3) for x, y, _, _ in cards]
    for (x1, y1), (x2, y2) in zip(pins, pins[1:]):
        board += f'<path d="M{x1} {y1} Q{(x1+x2)/2} {(y1+y2)/2+6} {x2} {y2}" stroke="#C2453E" stroke-width="1.2" fill="none"/>'
    for (x, y, col, t), (px, py) in zip(cards, pins):
        board += (f'<rect x="{x}" y="{y}" width="40" height="18" rx="1.5" fill="{col}"/>'
                  f'<text x="{x+20}" y="{y+12.4}" font-family="Inter" font-weight="700" font-size="5.4" fill="#2B3440" text-anchor="middle">{t}</text>'
                  f'<circle cx="{px}" cy="{py}" r="2.4" fill="#C2453E"/>')
    # low bookshelf (left middle)
    shelf = '<rect x="4" y="198" width="120" height="6" rx="1" fill="#D8CDB8"/>'
    for i, (w, hgt, col) in enumerate(((10, 34, "#F2C94C"), (8, 30, a), (12, 36, "#7FC4A4"), (9, 28, "#E9E2D3"), (11, 33, "#8DB6E8"), (8, 26, "#C2453E"))):
        x = 10 + sum(v[0] + 2 for v in ((10, 0, 0), (8, 0, 0), (12, 0, 0), (9, 0, 0), (11, 0, 0), (8, 0, 0))[:i])
        shelf += f'<rect x="{x}" y="{198-hgt}" width="{w}" height="{hgt}" rx="1" fill="{col}"/>'
    shelf += (f'<rect x="84" y="186" width="34" height="12" rx="2" fill="#FFFFFF"/><rect x="86" y="174" width="30" height="12" rx="2" fill="{st}"/>'
              '<text x="64" y="216" font-family="Inter" font-weight="800" font-size="5.6" fill="#BFD6D6" text-anchor="middle" letter-spacing="1">LEARNING SHELF</text>')
    # right: wall calendar with a few ticked days
    cal = ('<rect x="340" y="190" width="86" height="62" rx="3" fill="#FFFFFF"/>'
           f'<rect x="340" y="190" width="86" height="13" rx="3" fill="{a}"/><rect x="340" y="198" width="86" height="5" fill="{a}"/>'
           '<text x="383" y="200" font-family="Inter" font-weight="800" font-size="6.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">TRY-IT WEEKS</text>')
    for r in range(3):
        for k in range(6):
            x = 346 + k * 13; y = 208 + r * 14
            cal += f'<rect x="{x}" y="{y}" width="10" height="10" rx="1.5" fill="#EEF1F2"/>'
            if (r * 6 + k) in (1, 4, 8, 11, 15):
                cal += f'<path d="M{x+2} {y+5} L{x+4.5} {y+8} L{x+8.5} {y+2.5}" stroke="#3E8E6E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    # desk
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#B88A5E"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#9C744A"/>'
            + ''.join(f'<path d="M0 {y} L440 {y}" stroke="#A97E54" stroke-width="1.2" opacity="0.6"/>' for y in range(306, 640, 24)))
    # open notebook with a two-column plan (left on desk)
    note = ('<g transform="rotate(-7 60 262)"><rect x="10" y="238" width="104" height="52" rx="3" fill="#FFFFFF" stroke="#D8CDB8" stroke-width="1.5"/>'
            '<path d="M62 240 L62 288" stroke="#D8CDB8" stroke-width="1.5"/>'
            f'<text x="36" y="252" font-family="Inter" font-weight="800" font-size="6.4" fill="{st}" text-anchor="middle">HAVE</text>'
            f'<text x="88" y="252" font-family="Inter" font-weight="800" font-size="6.4" fill="{a}" text-anchor="middle">LEARN</text>'
            + ''.join(f'<rect x="18" y="{258+i*8}" width="{34-i*5}" height="3" rx="1.5" fill="#9AA6B2"/><rect x="70" y="{258+i*8}" width="{30-i*4}" height="3" rx="1.5" fill="#9AA6B2"/>' for i in range(4))
            + '</g>')
    # mug and compass (right on desk)
    right = (f'<rect x="352" y="250" width="26" height="30" rx="4" fill="{a}"/><path d="M378 256 Q390 258 388 268 Q386 276 378 274" stroke="{a}" stroke-width="4" fill="none"/>'
             '<path d="M358 244 Q360 236 356 230 M368 244 Q370 236 366 230" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.5" stroke-linecap="round"/>'
             '<circle cx="412" cy="266" r="16" fill="#E9C46A"/><circle cx="412" cy="266" r="12.5" fill="#FFFFFF"/>'
             '<path d="M412 256 L415 266 L412 276 L409 266 Z" fill="#C2453E"/><path d="M412 266 L415 266 L412 276 Z" fill="#2B3440"/><circle cx="412" cy="266" r="1.6" fill="#2B3440"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{post}{board}{shelf}{cal}{desk}{note}{right}"""


def _utility_overshirt(c):
    o = c["outfit"]; sh = c["outfit_shade"]; tee = c["tee"]; st = c["stripe"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    tee_shape = "M178 446 Q220 470 262 446 L262 640 L178 640 Z"
    stripes = ''.join(f'<rect x="170" y="{y}" width="100" height="5" fill="{st}"/>' for y in range(470, 640, 14))
    return f"""
    <defs><clipPath id="uoT"><path d="{tee_shape}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
    <path d="{tee_shape}" fill="{tee}"/>
    <g clip-path="url(#uoT)">{stripes}</g>
    <path d="M182 448 Q220 474 258 448" stroke="{tee}" stroke-width="6" fill="none"/>
    <path d="M172 446 L150 470 L184 600 L194 640 L178 640 L178 470 Z" fill="{o}"/>
    <path d="M268 446 L290 470 L256 600 L246 640 L262 640 L262 470 Z" fill="{o}"/>
    <path d="M172 446 L146 474 L170 500 L178 470 Z M268 446 L294 474 L270 500 L262 470 Z" fill="{sh}"/>
    <path d="M178 470 L178 640 M262 470 L262 640" stroke="{sh}" stroke-width="3"/>
    {''.join(f'<circle cx="270" cy="{y}" r="3.4" fill="#D9CBA8"/>' for y in (520, 566, 612))}
    <rect x="96" y="528" width="62" height="58" rx="5" fill="{o}" stroke="{sh}" stroke-width="3"/>
    <path d="M94 528 L160 528 L160 548 Q127 556 94 548 Z" fill="{sh}"/><circle cx="127" cy="548" r="3" fill="#D9CBA8"/>
    <rect x="282" y="528" width="62" height="58" rx="5" fill="{o}" stroke="{sh}" stroke-width="3"/>
    <path d="M280 528 L346 528 L346 548 Q313 556 280 548 Z" fill="{sh}"/><circle cx="313" cy="548" r="3" fill="#D9CBA8"/>
    <rect x="296" y="508" width="6" height="34" rx="2" fill="{a}"/><rect x="295" y="506" width="8" height="8" rx="2" fill="#2B3440"/>
    <circle cx="124" cy="506" r="9" fill="#FFFFFF" stroke="{st}" stroke-width="2"/>
    <path d="M124 499 L127 506 L124 513 L121 506 Z" fill="{a}"/>"""


def _blunt_bangs_waves(c):
    h = c["hair"]; hl = c["hair_light"]
    # shoulder-length waves with a blunt straight fringe at the brow
    top = (f'<path d="M122 300 C108 200 158 138 222 136 C288 138 336 200 318 300 C316 278 312 258 306 244 '
           f'L136 244 C130 258 126 278 122 300 Z" fill="{h}"/>'
           f'<path d="M136 252 C132 232 136 220 142 212 L298 212 C304 220 308 232 304 252 Q290 240 276 246 Q262 238 248 244 Q234 236 220 242 Q206 236 192 244 Q178 238 164 246 Q150 240 136 252 Z" fill="{h}"/>')
    sides = (f'<path d="M124 250 C112 300 120 350 108 392 C122 404 142 400 150 386 C140 350 142 300 140 252 Z" fill="{h}"/>'
             f'<path d="M316 250 C328 300 320 350 332 392 C318 404 298 400 290 386 C300 350 298 300 300 252 Z" fill="{h}"/>')
    shine = (f'<path d="M168 168 C196 152 240 150 274 164" stroke="{hl}" stroke-width="6" fill="none" opacity="0.55" stroke-linecap="round"/>'
             + ''.join(f'<path d="M{x} 222 L{x+2} 244" stroke="{hl}" stroke-width="2" opacity="0.5" stroke-linecap="round"/>' for x in range(156, 290, 18))
             + f'<path d="M126 300 C122 330 128 356 118 384 M314 300 C318 330 312 356 322 384" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.55" stroke-linecap="round"/>')
    return top + sides + shine

def _blunt_bangs_waves_back(c):
    h = c["hair_dark"]
    return (f'<path d="M118 260 C100 320 104 380 92 420 C110 438 146 436 160 414 C150 380 150 320 150 270 Z" fill="{h}"/>'
            f'<path d="M322 260 C340 320 336 380 348 420 C330 438 294 436 280 414 C290 380 290 320 290 270 Z" fill="{h}"/>')


def _layover_room(c):
    a = c["accent"]; o = c["outfit"]; g = c["gold"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.14"/>'
    # big window onto made-up hillside rooftops, a river and a yellow tram (top left to centre)
    win = ('<rect x="6" y="20" width="196" height="150" rx="4" fill="#FFFFFF"/>'
           '<defs><clipPath id="lrW"><rect x="12" y="26" width="184" height="138" rx="2"/></clipPath></defs>'
           '<g clip-path="url(#lrW)"><rect x="12" y="26" width="184" height="138" fill="#9FD0EA"/>'
           '<circle cx="168" cy="48" r="11" fill="#FFF1C2"/>'
           '<path d="M12 92 L196 84 L196 112 L12 112 Z" fill="#5E9FC4"/>'
           '<path d="M12 104 Q60 88 110 100 Q150 90 196 98 L196 164 L12 164 Z" fill="#E9D7B8"/>')
    for i, (x, y, w, h, col) in enumerate(((14, 112, 26, 26, "#F4EFE6"), (42, 106, 22, 32, "#F2C94C"), (66, 114, 28, 24, "#F7F5F0"),
                                           (96, 108, 24, 30, "#E8A07A"), (122, 116, 30, 22, "#F4EFE6"), (154, 110, 22, 28, "#9CC7C0"), (178, 114, 22, 24, "#F7F5F0"))):
        win += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/><path d="M{x-2} {y} L{x+w/2} {y-9} L{x+w+2} {y} Z" fill="#C8643E"/>'
                + ''.join(f'<rect x="{x+4+k*8}" y="{y+6}" width="4" height="6" fill="#6B7B8C" opacity="0.7"/>' for k in range(max(1, (w-6)//8))))
    win += ('<path d="M12 140 L196 140" stroke="#8A8F96" stroke-width="2"/>'
            f'<rect x="58" y="128" width="44" height="18" rx="3" fill="#F2C230"/><rect x="58" y="142" width="44" height="4" fill="#C8643E"/>'
            + ''.join(f'<rect x="{x}" y="132" width="7" height="6" rx="1" fill="#DDEFF7"/>' for x in (62, 71, 80, 89))
            + '<path d="M80 128 L84 118 L92 118" stroke="#2B3440" stroke-width="1.2" fill="none"/>'
            '<path d="M14 152 L196 152 L196 164 L14 164 Z" fill="#D9C8A6"/></g>'
            '<path d="M104 26 L104 164" stroke="#FFFFFF" stroke-width="4"/>'
            f'<path d="M2 18 L24 18 L20 176 L2 176 Z M206 18 L184 18 L188 176 L206 176 Z" fill="{a}" opacity="0.85"/>'
            '<rect x="0" y="172" width="210" height="8" rx="2" fill="#C9B79C"/>')
    # rotation card pinned on the wall (top right)
    rot = ('<rect x="330" y="26" width="102" height="122" rx="4" fill="#FFFFFF"/>'
           f'<rect x="330" y="26" width="102" height="20" rx="4" fill="{o}"/><rect x="330" y="38" width="102" height="8" fill="{o}"/>'
           + _lark(348, 36, 0.8, body="#F7F5F0", belly="#FFFFFF") +
           '<text x="392" y="40" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">LARKHAVEN</text>'
           '<text x="381" y="58" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle" letter-spacing="1">MY ROTATION</text>')
    for i, (d, t, done) in enumerate((("DAY 1", "FLY OUT", True), ("DAY 2", "LAYOVER", True), ("DAY 3", "FLY HOME", False), ("DAY 4", "DAY OFF", False))):
        y = 66 + i * 19
        rot += (f'<rect x="338" y="{y}" width="86" height="15" rx="2" fill="{"#EAF4F2" if done else "#F3F4F6"}"/>'
                f'<text x="344" y="{y+10.4}" font-family="Inter" font-weight="800" font-size="5.6" fill="{o}">{d}</text>'
                f'<text x="370" y="{y+10.4}" font-family="Inter" font-weight="700" font-size="5.6" fill="#2B3440">{t}</text>')
        if done:
            rot += f'<path d="M410 {y+8} L413 {y+11} L419 {y+4}" stroke="#3E8E6E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    rot += f'<circle cx="381" cy="28" r="3" fill="{a}"/>'
    # phrase sticky notes beside the card
    notes = ''
    for (x, y, col, t, ang) in ((262, 30, "#FFE7A0", "OLÁ!", -6), (268, 70, "#CDE8F5", "OBRIGADA", 4), (258, 110, "#F7D3C4", "ÁGUA?", -3)):
        notes += (f'<g transform="rotate({ang} {x+26} {y+15})"><rect x="{x}" y="{y}" width="52" height="30" rx="1.5" fill="{col}"/>'
                  f'<text x="{x+26}" y="{y+19}" font-family="Inter" font-weight="800" font-size="7" fill="#2B3440" text-anchor="middle">{t}</text></g>')
    # wardrobe edge with a uniform hat and garment bag (right middle)
    ward = ('<rect x="346" y="160" width="90" height="122" fill="#B98F66"/><rect x="352" y="166" width="78" height="116" fill="#A57B54"/>'
            '<path d="M362 176 L420 176" stroke="#8A8F96" stroke-width="3"/>'
            f'<path d="M378 176 L370 190 L360 266 L408 266 L398 190 L390 176 Z" fill="{o}"/><path d="M384 176 L384 168" stroke="#8A8F96" stroke-width="2"/>'
            f'<path d="M378 190 L384 214 L390 190" stroke="{c["outfit_shade"]}" stroke-width="3" fill="none"/>'
            f'<rect x="404" y="210" width="20" height="40" rx="3" fill="#2B3440"/><rect x="410" y="216" width="8" height="6" rx="1" fill="{g}"/>')
    # desk
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#E3D3BC"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#C9B79C"/>')
    # wheeled crew trolley bag standing on the left
    bag = (f'<rect x="20" y="196" width="68" height="96" rx="8" fill="#22303F"/>'
           '<rect x="30" y="206" width="48" height="76" rx="4" fill="none" stroke="#3A4A5C" stroke-width="2"/>'
           '<path d="M42 196 L42 176 L66 176 L66 196" stroke="#8A8F96" stroke-width="4" fill="none"/>'
           f'<rect x="66" y="214" width="20" height="28" rx="3" fill="#FFFFFF" transform="rotate(8 76 228)"/>'
           f'<rect x="68" y="218" width="16" height="6" rx="1" fill="{o}" transform="rotate(8 76 228)"/>'
           f'<path d="M76 204 L76 214" stroke="{a}" stroke-width="2"/>')
    # on desk: study notebook with flashcards, a cup, and a phone
    stuff = ('<g transform="rotate(-6 80 262)"><rect x="24" y="244" width="96" height="44" rx="3" fill="#FFFFFF" stroke="#C9B79C" stroke-width="1.5"/>'
             f'<rect x="24" y="244" width="96" height="9" rx="3" fill="{o}"/>'
             '<text x="72" y="251" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">MY STUDY NOTES</text>'
             + ''.join(f'<rect x="32" y="{259+i*7}" width="{72-i*10}" height="3" rx="1.5" fill="#9AA6B2"/>' for i in range(4)) + '</g>'
             f'<rect x="128" y="258" width="34" height="22" rx="2" fill="#FFE7A0" transform="rotate(5 145 269)"/>'
             '<text x="145" y="272" font-family="Inter" font-weight="800" font-size="7" fill="#2B3440" text-anchor="middle" transform="rotate(5 145 269)">Q?</text>'
             f'<rect x="352" y="250" width="26" height="30" rx="4" fill="#FFFFFF"/><path d="M378 256 Q390 258 388 268 Q386 276 378 274" stroke="#FFFFFF" stroke-width="4" fill="none"/>'
             f'<rect x="352" y="258" width="26" height="6" fill="{a}"/>'
             '<path d="M358 244 Q360 236 356 230 M368 244 Q370 236 366 230" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.7" stroke-linecap="round"/>'
             '<rect x="396" y="256" width="20" height="34" rx="4" fill="#2B3440" transform="rotate(12 406 273)"/>'
             f'<rect x="399" y="260" width="14" height="24" rx="2" fill="#9FD0EA" transform="rotate(12 406 273)"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{notes}{rot}{ward}{bag}{desk}{stuff}"""


def _crew_jacket_scarf(c):
    o = c["outfit"]; sh = c["outfit_shade"]; bl = c["blouse"]; a = c["accent"]; g = c["gold"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="cjT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#cjT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      <path d="M110 640 L120 560 M330 640 L320 560" stroke="{sh}" stroke-width="3"/>
    </g>
    <path d="M180 446 L220 540 L260 446 Z" fill="{bl}"/>
    <path d="M192 448 Q220 478 248 448 Z" fill="{c["skin_shade"]}"/>
    <path d="M172 446 L148 476 L174 506 L160 520 L214 600 L220 548 Z" fill="{o}"/>
    <path d="M268 446 L292 476 L266 506 L280 520 L226 600 L220 548 Z" fill="{o}"/>
    <path d="M172 446 L148 476 L174 506 L160 520 L214 600" stroke="{sh}" stroke-width="3" fill="none" stroke-linejoin="round"/>
    <path d="M268 446 L292 476 L266 506 L280 520 L226 600" stroke="{sh}" stroke-width="3" fill="none" stroke-linejoin="round"/>
    <path d="M186 452 Q220 474 254 452 L250 466 Q220 486 190 466 Z" fill="{a}"/>
    <path d="M232 470 L262 500 L250 512 Z M232 470 L246 514 L232 520 Z" fill="{a}"/>
    <path d="M226 468 Q236 462 244 472 Q236 482 226 476 Z" fill="{a}" stroke="#D9614A" stroke-width="1.5"/>
    <path d="M196 462 Q220 476 244 462" stroke="#FFFFFF" stroke-width="1.5" fill="none" opacity="0.5" stroke-dasharray="3 3"/>
    {''.join(f'<circle cx="220" cy="{y}" r="4" fill="{g}"/>' for y in (588, 618))}
    <path d="M290 522 Q306 514 322 522 L318 526 Q306 520 294 526 Z M290 522 L286 518 M322 522 L326 518" fill="{g}" stroke="{g}" stroke-width="2" stroke-linecap="round"/>
    <circle cx="306" cy="522" r="4" fill="{g}"/>
    <rect x="114" y="520" width="54" height="16" rx="3" fill="{g}"/><rect x="116" y="522" width="50" height="12" rx="2" fill="#FFFFFF"/>
    <text x="141" y="531" font-family="Inter" font-weight="800" font-size="8" fill="{o}" text-anchor="middle" letter-spacing="1">ROSA</text>
    <rect x="292" y="560" width="56" height="4" rx="2" fill="{sh}"/>"""


def _side_part_bun(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]; a = c["accent"]
    # sleek hair with a deep left side part, swept smoothly back to a low bun
    top = (f'<path d="M124 300 C110 200 160 140 214 138 C292 136 336 198 318 302 C314 270 306 246 292 230 '
           f'C262 214 222 206 182 196 C160 214 140 240 132 264 C128 276 126 288 124 300 Z" fill="{h}"/>'
           f'<path d="M182 196 C210 176 250 170 290 186" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.6"/>'
           f'<path d="M182 196 C220 206 262 214 292 230 C304 248 312 270 316 296" stroke="{hl}" stroke-width="3" fill="none" opacity="0.55" stroke-linecap="round"/>'
           f'<path d="M160 168 C176 156 196 148 214 146" stroke="{hl}" stroke-width="6" fill="none" opacity="0.55" stroke-linecap="round"/>'
           f'<path d="M140 236 C150 220 166 206 182 198" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>')
    return top

def _side_part_bun_back(c):
    h = c["hair"]; hl = c["hair_light"]; a = c["accent"]
    return (f'<ellipse cx="300" cy="372" rx="36" ry="30" fill="{h}"/>'
            f'<path d="M276 360 Q300 346 328 362 M278 380 Q302 368 330 384" stroke="{hl}" stroke-width="3" fill="none" opacity="0.5" stroke-linecap="round"/>'
            f'<path d="M318 350 Q326 370 320 392" stroke="{a}" stroke-width="6" fill="none" stroke-linecap="round"/>')


def _wave(x, y, w, col, sw=2.4):
    return f'<path d="M{x} {y} q{w/4} -{w/8} {w/2} 0 t{w/2} 0" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'

def _design_atelier(c):
    a = c["accent"]; o = c["outfit"]; t = c["teal"]
    glow = '<circle cx="220" cy="236" r="178" fill="#FFFFFF" opacity="0.10"/>'
    # TIDEWREN STUDIO sign above the head (centre top)
    sign = (f'<rect x="138" y="20" width="164" height="38" rx="6" fill="#FFFFFF" opacity="0.94"/>'
            + _wren(160, 41, 0.9, col=o) +
            f'<text x="230" y="37" font-family="Inter" font-weight="800" font-size="11" fill="{o}" text-anchor="middle" letter-spacing="2.2">TIDEWREN</text>'
            f'<text x="230" y="51" font-family="Inter" font-weight="700" font-size="6.6" fill="#5A6070" text-anchor="middle" letter-spacing="2">STUDIO · ATELIER</text>'
            + _wave(272, 44, 22, t, 2))
    # mood board (top left): LOW TIDE capsule, swatches, hand sketches and a CONCEPT ONLY print
    board = ('<rect x="10" y="24" width="118" height="150" rx="3" fill="#F4EFE6" stroke="#CBBFA9" stroke-width="2"/>'
             f'<text x="69" y="38" font-family="Inter" font-weight="800" font-size="7.4" fill="{o}" text-anchor="middle" letter-spacing="1.4">LOW TIDE</text>'
             '<text x="69" y="47" font-family="Inter" font-weight="700" font-size="5" fill="#5A6070" text-anchor="middle" letter-spacing="1.2">CAPSULE · 3 PIECES</text>')
    # three hand sketches: wrap jacket, wide trousers, shirt dress
    for i, x in enumerate((18, 54, 90)):
        board += f'<rect x="{x}" y="54" width="32" height="48" fill="#FFFFFF" transform="rotate({(-3, 2, -2)[i]} {x+16} 78)"/>'
    board += (f'<path d="M28 62 L42 60 L46 92 L24 94 Z M28 62 L36 76 L42 60" stroke="#2B3440" stroke-width="1.3" fill="none"/>'
              f'<path d="M64 60 L78 60 L82 94 L73 94 L71 70 L69 94 L60 94 Z" stroke="#2B3440" stroke-width="1.3" fill="none"/>'
              f'<path d="M102 60 L110 60 L112 66 L116 94 L96 94 L100 66 Z M106 60 L106 94" stroke="#2B3440" stroke-width="1.3" fill="none"/>')
    for (x, y, col) in ((18, 110, "#3E5F8A"), (40, 110, t), (62, 110, "#E8DCC4"), (84, 110, a), (106, 110, "#7A8B6E")):
        board += f'<rect x="{x}" y="{y}" width="18" height="18" fill="{col}"/><path d="M{x} {y+18} l3 3 l3 -3 l3 3 l3 -3 l3 3 l3 -3" stroke="{col}" stroke-width="1.2" fill="none"/>'
    board += ('<rect x="18" y="134" width="56" height="34" fill="#BFD7E0"/>'
              + _wave(22, 152, 24, "#FFFFFF", 1.6) + _wave(44, 158, 24, "#FFFFFF", 1.6) +
              f'<rect x="20" y="160" width="44" height="7" rx="1" fill="{a}"/>'
              '<text x="42" y="165.4" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">CONCEPT ONLY</text>'
              '<rect x="80" y="136" width="42" height="30" rx="1" fill="#FFE7A0" transform="rotate(4 101 151)"/>'
              '<text x="101" y="148" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle" transform="rotate(4 101 151)">MY SKETCH</text>'
              '<text x="101" y="157" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle" transform="rotate(4 101 151)">FIRST</text>'
              + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{a}"/>' for x, y in ((34, 56), (70, 56), (106, 56), (46, 136), (101, 137))))
    # tech pack sheet (top right)
    tp = ('<rect x="328" y="24" width="104" height="132" rx="3" fill="#FFFFFF"/>'
          f'<rect x="328" y="24" width="104" height="16" rx="3" fill="{o}"/><rect x="328" y="34" width="104" height="6" fill="{o}"/>'
          '<text x="380" y="35" font-family="Inter" font-weight="800" font-size="6.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">TECH PACK · DRAFT</text>'
          '<text x="336" y="52" font-family="Inter" font-weight="800" font-size="5.6" fill="#2B3440">STYLE: WRAP JACKET</text>'
          '<path d="M346 60 L366 58 L372 98 L340 100 Z M346 60 L356 78 L366 58" stroke="#2B3440" stroke-width="1.2" fill="none"/>'
          '<path d="M342 80 L370 80" stroke="#9AA6B2" stroke-width="0.8" stroke-dasharray="2 2"/>')
    for i, (k, v) in enumerate((("FABRIC", "SUPPLIER"), ("FIBRE", "TEST DATA"), ("FIT", "SOL ✓"), ("SIZES", "TO CHECK"))):
        y = 62 + i * 12
        tp += (f'<text x="380" y="{y}" font-family="Inter" font-weight="800" font-size="4.6" fill="#5A6070">{k}</text>'
               f'<text x="380" y="{y+6}" font-family="Inter" font-weight="700" font-size="4.6" fill="#2B3440">{v}</text>')
    tp += (f'<rect x="336" y="114" width="88" height="34" rx="2" fill="#FFF4F0" stroke="{a}" stroke-width="1"/>'
           f'<text x="380" y="127" font-family="Inter" font-weight="800" font-size="5.4" fill="{a}" text-anchor="middle">CHECK EVERY</text>'
           f'<text x="380" y="137" font-family="Inter" font-weight="800" font-size="5.4" fill="{a}" text-anchor="middle">MEASUREMENT</text>'
           f'<circle cx="380" cy="26" r="3" fill="{t}"/>')
    # fabric bolts shelf (right middle)
    shelf = '<rect x="330" y="214" width="110" height="5" fill="#8A6448"/>'
    for i, (col, st) in enumerate((("#3E5F8A", "#2E4A6E"), (t, "#1C6F70"), ("#E8DCC4", "#CDBE9F"), (a, "#C65A40"))):
        x = 334 + i * 26
        shelf += (f'<rect x="{x}" y="170" width="22" height="44" rx="3" fill="{col}"/>'
                  f'<path d="M{x+4} 170 L{x+4} 214 M{x+11} 170 L{x+11} 214 M{x+18} 170 L{x+18} 214" stroke="{st}" stroke-width="1.2" opacity="0.6"/>'
                  f'<ellipse cx="{x+11}" cy="170" rx="11" ry="3" fill="{st}"/>')
    # dress form wearing a pinned calico toile (left, below the mood board)
    form = ('<rect x="62" y="262" width="4" height="30" fill="#5A4636"/>'
            '<path d="M44 292 L84 292" stroke="#5A4636" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M44 196 C40 210 46 222 50 232 C44 244 42 256 48 266 L80 266 C86 256 84 244 78 232 C82 222 88 210 84 196 C74 190 54 190 44 196 Z" fill="#EFE5D0" stroke="#CDBE9F" stroke-width="1.5"/>'
            '<rect x="58" y="184" width="12" height="10" rx="2" fill="#5A4636"/>'
            '<path d="M64 196 L64 266 M50 232 L78 232" stroke="#9AA6B2" stroke-width="1" stroke-dasharray="2 2"/>'
            '<path d="M44 196 L64 230 L84 196" stroke="#B9AA86" stroke-width="1.4" fill="none"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="{a}"/><path d="M{x} {y} l5 -4" stroke="#8A8F96" stroke-width="0.8"/>' for x, y in ((52, 208), (76, 210), (56, 248), (72, 250), (64, 262)))
            + '<rect x="40" y="236" width="20" height="10" rx="1" fill="#FFFFFF" transform="rotate(-8 50 241)"/>'
            '<text x="50" y="243.4" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(-8 50 241)">TOILE 2</text>')
    # cutting table
    desk = ('<path d="M-10 290 L450 290 L450 640 L-10 640 Z" fill="#D9C7A8"/>'
            '<rect x="-10" y="284" width="460" height="10" fill="#B99E78"/>'
            + ''.join(f'<path d="M{x} 294 L{x} 300" stroke="#8A7458" stroke-width="1"/>' for x in range(0, 440, 12)))
    # on the table: scissors, tape measure, pin cushion, a swatch, and a tablet with PRODUCT COPY · DRAFT
    stuff = ('<g transform="rotate(-14 36 276)"><path d="M14 272 L58 278 M14 280 L58 274" stroke="#8A8F96" stroke-width="3" stroke-linecap="round"/>'
             f'<circle cx="62" cy="272" r="5" fill="none" stroke="{o}" stroke-width="3"/><circle cx="62" cy="282" r="5" fill="none" stroke="{o}" stroke-width="3"/></g>'
             '<path d="M88 282 Q104 268 122 278 Q138 286 150 276" stroke="#F2C94C" stroke-width="5" fill="none" stroke-linecap="round"/>'
             + ''.join(f'<path d="M{96 + i*9} 276 l0 4" stroke="#2B3440" stroke-width="0.8"/>' for i in range(6)) +
             f'<rect x="326" y="244" width="64" height="44" rx="4" fill="#2B3440"/><rect x="330" y="248" width="56" height="36" rx="2" fill="#F7F5F0"/>'
             f'<rect x="330" y="248" width="56" height="8" rx="2" fill="{t}"/>'
             '<text x="358" y="254" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">COPY · DRAFT</text>'
             + ''.join(f'<rect x="334" y="{260+i*6}" width="{44-i*8}" height="2.4" rx="1" fill="#9AA6B2"/>' for i in range(3)) +
             f'<rect x="336" y="277" width="40" height="5" rx="1" fill="{a}"/>'
             '<text x="356" y="281" font-family="Inter" font-weight="800" font-size="3.6" fill="#FFFFFF" text-anchor="middle">CHECK, THEN POST</text>'
             f'<ellipse cx="412" cy="280" rx="14" ry="8" fill="{a}"/><ellipse cx="412" cy="276" rx="12" ry="7" fill="#D9614A"/>'
             + ''.join(f'<path d="M{x} 274 L{x+2} 264" stroke="#8A8F96" stroke-width="1"/><circle cx="{x+2}" cy="264" r="1.8" fill="{col}"/>' for x, col in ((404, t), (410, "#F2C94C"), (416, "#FFFFFF"), (420, o))))
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{sign}{board}{tp}{shelf}{form}{desk}{stuff}"""


def _indigo_smock(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["teal"]; tee = c["tee"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    stitch = '#C9D4E6'
    return f"""
    <defs><clipPath id="isT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#isT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L110 640 Z M406 640 L406 566 C402 522 374 494 342 482 L330 640 Z" fill="{sh}"/>
      <path d="M110 640 L114 556 M330 640 L326 556" stroke="{stitch}" stroke-width="1.6" stroke-dasharray="4 3" opacity="0.7"/>
      <path d="M60 560 Q220 590 380 560" stroke="{sh}" stroke-width="3" fill="none"/>
      <path d="M60 566 Q220 596 380 566" stroke="{stitch}" stroke-width="1.4" fill="none" stroke-dasharray="4 3" opacity="0.6"/>
    </g>
    <path d="M176 446 Q220 492 264 446 L258 444 Q220 482 182 444 Z" fill="{tee}"/>
    <path d="M182 446 Q220 484 258 446 Z" fill="{c["skin_shade"]}"/>
    <path d="M176 446 Q220 500 264 446" stroke="{sh}" stroke-width="4" fill="none"/>
    <path d="M180 452 Q220 502 260 452" stroke="{stitch}" stroke-width="1.4" fill="none" stroke-dasharray="4 3" opacity="0.8"/>
    <path d="M220 492 L220 560" stroke="{sh}" stroke-width="3"/>
    {''.join(f'<circle cx="226" cy="{y}" r="3.4" fill="{tee}"/>' for y in (506, 530, 554))}
    <rect x="276" y="584" width="70" height="56" rx="4" fill="{o}" stroke="{sh}" stroke-width="3"/>
    <path d="M280 590 L342 590" stroke="{stitch}" stroke-width="1.4" stroke-dasharray="4 3" opacity="0.8"/>
    <rect x="292" y="562" width="7" height="30" rx="2" fill="#F2C94C" transform="rotate(-6 295 577)"/>
    <path d="M308 566 L326 566 L320 590 L310 590 Z" fill="#FFFFFF" transform="rotate(8 317 578)"/>
    <ellipse cx="146" cy="512" rx="17" ry="12" fill="{a}"/><ellipse cx="146" cy="508" rx="15" ry="10" fill="#D9614A"/>
    <path d="M134 508 Q146 496 158 508" stroke="#C04F3A" stroke-width="1.2" fill="none"/>
    {''.join(f'<path d="M{x} 506 L{x+dx} 494" stroke="#9AA0A8" stroke-width="1.2"/><circle cx="{x+dx}" cy="494" r="2.4" fill="{col}"/>' for x, dx, col in ((138, -3, t), (144, 0, "#F2C94C"), (150, 2, "#FFFFFF"), (156, 4, t)))}
    <rect x="114" y="560" width="62" height="17" rx="3" fill="{tee}"/>
    <text x="145" y="571.5" font-family="Inter" font-weight="800" font-size="7.2" fill="{o}" text-anchor="middle" letter-spacing="1">IMANI</text>
    <path d="M118 574 L172 574" stroke="{t}" stroke-width="1.6"/>"""


def _braided_top_bun(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]; a = c["accent"]
    # braids pulled up from a neat hairline into a high bun, with a teal-and-coral wrap band
    cap = (f'<path d="M122 296 C108 196 160 140 220 138 C282 140 334 196 318 296 C314 268 306 246 296 230 '
           f'C270 210 170 210 144 230 C134 246 126 268 122 296 Z" fill="{h}"/>')
    lines = ''
    for i, x in enumerate(range(146, 300, 13)):
        lines += f'<path d="M{x} {230 - abs(220 - x) * 0.1:.0f} Q{(x + 220) / 2:.0f} 170 {220 + (x - 220) * 0.18:.0f} 112" stroke="{hl}" stroke-width="2" fill="none" opacity="0.55"/>'
    bun = (f'<ellipse cx="220" cy="100" rx="50" ry="36" fill="{h}"/>'
           + ''.join(f'<path d="M{176 + k*4} {92 + k*6} Q220 {70 + k*10} {264 - k*4} {92 + k*6}" stroke="{hl}" stroke-width="2.4" fill="none" opacity="0.5"/>' for k in range(5))
           + ''.join(f'<path d="M{x} 74 l4 6 l-4 6 l4 6 l-4 6" stroke="{hd}" stroke-width="1.6" fill="none" opacity="0.7"/>' for x in (196, 214, 232, 248))
           + f'<path d="M172 120 Q220 140 268 120 L266 132 Q220 152 174 132 Z" fill="{c["teal"]}"/>'
           f'<path d="M174 126 Q220 146 266 126" stroke="{a}" stroke-width="3" fill="none"/>')
    edge = f'<path d="M144 232 C172 214 268 214 296 232" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.6"/>'
    return bun + cap + lines + edge

def _braided_top_bun_back(c):
    h = c["hair_dark"]; hl = c["hair_light"]
    # two long braids falling behind the shoulders
    out = ''
    for x0, sgn in ((132, -1), (308, 1)):
        for i in range(9):
            x = x0 + sgn * (6 + i * 1.5); y = 250 + i * 22
            out += f'<ellipse cx="{x:.1f}" cy="{y}" rx="9" ry="12" fill="{h}" transform="rotate({sgn * (18 if i % 2 else -18)} {x:.1f} {y})"/>'
        out += f'<path d="M{x0 + sgn*20} 444 l0 14" stroke="{c["accent"]}" stroke-width="5" stroke-linecap="round"/>'
    return out

def _fern(x, y, k=1.0, col="#4E8B5A"):
    # a small fern frond: curved stem with paired leaflets shrinking to the tip
    s = f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 Q4 -16 0 -34 Q-3 -40 2 -44" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    for i in range(6):
        yy = -5 - i * 6.2; L = 10 - i * 1.3
        s += (f'<ellipse cx="{-L/2-0.5:.1f}" cy="{yy:.1f}" rx="{L/2:.1f}" ry="2.2" fill="{col}" transform="rotate(-24 0 {yy:.1f})"/>'
              f'<ellipse cx="{L/2+1.5:.1f}" cy="{yy:.1f}" rx="{L/2:.1f}" ry="2.2" fill="{col}" transform="rotate(24 0 {yy:.1f})"/>')
    return s + '</g>'


def _care_round_office(c):
    a = c["accent"]; o = c["outfit"]; f = c["fern"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.16"/>'
    # window onto a made-up terraced street with a small fern-green hatchback (top left)
    win = ('<rect x="6" y="20" width="150" height="150" rx="4" fill="#FFFFFF"/>'
           '<defs><clipPath id="crW"><rect x="12" y="26" width="138" height="138" rx="2"/></clipPath></defs>'
           '<g clip-path="url(#crW)"><rect x="12" y="26" width="138" height="138" fill="#B9DCEB"/>'
           '<ellipse cx="54" cy="46" rx="22" ry="7" fill="#FFFFFF" opacity="0.8"/>')
    for i, col in enumerate(("#C8735A", "#D99A6C", "#B9644E", "#D08A62")):
        x = 6 + i * 38
        win += (f'<rect x="{x}" y="64" width="38" height="70" fill="{col}"/><path d="M{x} 64 L{x+19} 52 L{x+38} 64 Z" fill="#5E5A66"/>'
                f'<rect x="{x+6}" y="74" width="10" height="12" fill="#EAF4F8"/><rect x="{x+22}" y="74" width="10" height="12" fill="#EAF4F8"/>'
                f'<rect x="{x+14}" y="106" width="10" height="28" fill="#3E4A5C"/>')
    win += ('<rect x="12" y="134" width="138" height="30" fill="#9AA3AE"/><rect x="12" y="134" width="138" height="5" fill="#C9CED4"/>'
            f'<path d="M58 152 L62 140 Q66 136 76 136 L96 136 Q104 136 108 144 L114 146 Q118 148 118 152 Z" fill="{f}"/>'
            '<rect x="68" y="139" width="12" height="7" rx="1" fill="#DDEFF7"/><rect x="83" y="139" width="12" height="7" rx="1" fill="#DDEFF7"/>'
            '<circle cx="70" cy="153" r="5" fill="#2B3440"/><circle cx="106" cy="153" r="5" fill="#2B3440"/>'
            '<path d="M134 164 L134 98" stroke="#2B3440" stroke-width="2.5"/><rect x="128" y="92" width="12" height="7" rx="2" fill="#2B3440"/></g>'
            '<path d="M81 26 L81 164" stroke="#FFFFFF" stroke-width="4"/>'
            '<rect x="0" y="166" width="162" height="8" rx="2" fill="#C9C1B0"/>')
    # provider sign above the head, kept high and small
    sign = (f'<rect x="170" y="22" width="132" height="26" rx="5" fill="{f}"/>' + _fern(186, 44, 0.48, "#FFFFFF") +
            '<text x="242" y="39" font-family="Inter" font-weight="800" font-size="8.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">QUILLFERN</text>'
            '<text x="242" y="58" font-family="Inter" font-weight="700" font-size="6" fill="#3E4A40" text-anchor="middle" letter-spacing="1.5">HOME CARE · THE OFFICE</text>')
    # TODAY'S ROUND whiteboard (top right)
    board = ('<rect x="316" y="22" width="118" height="140" rx="4" fill="#FFFFFF" stroke="#A9B2B8" stroke-width="3"/>'
             f'<text x="375" y="40" font-family="Inter" font-weight="800" font-size="7.4" fill="{o}" text-anchor="middle" letter-spacing="1">TODAY\'S ROUND</text>'
             f'<path d="M330 46 L420 46" stroke="{a}" stroke-width="2"/>')
    for i, (t, done) in enumerate((("OFFICE", True), ("ROTA", True), ("HANDOVER", True), ("THE HOUSE", False), ("WORDS", False), ("CAR PARK", False), ("KITCHEN", False))):
        y = 58 + i * 14.5
        board += (f'<circle cx="332" cy="{y-2.5}" r="5" fill="{o if done else "#FFFFFF"}" stroke="{o}" stroke-width="1.5"/>'
                  f'<text x="332" y="{y}" font-family="Inter" font-weight="800" font-size="5.4" fill="{"#FFFFFF" if done else o}" text-anchor="middle">{i+1}</text>'
                  f'<text x="342" y="{y}" font-family="Inter" font-weight="700" font-size="6.4" fill="#2B3440">{t}</text>')
        if done:
            board += f'<path d="M410 {y-4} L413 {y-1} L419 {y-8}" stroke="#3E8E6E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    board += '<path d="M330 158 Q372 146 404 156" stroke="#5B6FB8" stroke-width="1.4" fill="none"/>'
    # noticeboard on the right (below whiteboard): safeguarding and AI policy notes, kept above the mug
    notice = ('<rect x="344" y="170" width="90" height="70" rx="3" fill="#C99C6B"/><rect x="349" y="175" width="80" height="60" fill="#D9B48A"/>'
              f'<rect x="354" y="179" width="70" height="30" fill="#FFFFFF" transform="rotate(-2 389 194)"/>'
              f'<rect x="354" y="179" width="70" height="8" fill="{a}" transform="rotate(-2 389 194)"/>'
              '<text x="389" y="185.6" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" transform="rotate(-2 389 194)">SAFEGUARDING</text>'
              '<text x="389" y="196" font-family="Inter" font-weight="700" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(-2 389 194)">A WORRY?</text>'
              '<text x="389" y="204.5" font-family="Inter" font-weight="800" font-size="4.8" fill="#B23A3A" text-anchor="middle" transform="rotate(-2 389 194)">TELL THE LEAD</text>'
              '<rect x="362" y="212" width="52" height="19" fill="#CDE8F5" transform="rotate(3 388 221)"/>'
              '<text x="388" y="220" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(3 388 221)">AI POLICY</text>'
              '<text x="388" y="227.5" font-family="Inter" font-weight="700" font-size="4.4" fill="#2B3440" text-anchor="middle" transform="rotate(3 388 221)">ASK NIA</text>'
              f'<circle cx="389" cy="179" r="2.5" fill="#B23A3A"/><circle cx="388" cy="212" r="2.2" fill="{o}"/>')
    # desk
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#D8CCB8"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#B9AC96"/>')
    # on desk: handover book, tea mug, car keys with a fern keyring, phone
    stuff = ('<g transform="rotate(-5 78 262)"><rect x="22" y="242" width="104" height="46" rx="3" fill="#FFFFFF" stroke="#B9AC96" stroke-width="1.5"/>'
             f'<rect x="22" y="242" width="104" height="10" rx="3" fill="{f}"/>'
             '<text x="74" y="250" font-family="Inter" font-weight="800" font-size="5.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">HANDOVER</text>'
             + ''.join(f'<rect x="30" y="{258+i*7}" width="{78-i*12}" height="3" rx="1.5" fill="#9AA6B2"/>' for i in range(3)) +
             f'<text x="120" y="284" font-family="Inter" font-weight="800" font-size="4.6" fill="{o}" text-anchor="end">CHECK · APPROVE</text></g>'
             f'<rect x="352" y="250" width="26" height="30" rx="4" fill="{o}"/><path d="M378 256 Q390 258 388 268 Q386 276 378 274" stroke="{o}" stroke-width="4" fill="none"/>'
             '<path d="M358 244 Q360 236 356 230 M368 244 Q370 236 366 230" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.7" stroke-linecap="round"/>'
             '<circle cx="150" cy="276" r="7" fill="none" stroke="#8A8F96" stroke-width="2"/><path d="M155 280 L170 290 L168 293 L163 290 L161 293 L153 284" fill="#B8BEC6"/>'
             + _fern(142, 290, 0.38, f) +
             '<rect x="398" y="256" width="20" height="34" rx="4" fill="#2B3440" transform="rotate(12 408 273)"/>'
             '<rect x="401" y="260" width="14" height="24" rx="2" fill="#B9DCEB" transform="rotate(12 408 273)"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{sign}{board}{notice}{desk}{stuff}"""


def _care_tunic_gilet(c):
    o = c["outfit"]; sh = c["outfit_shade"]; gi = c["gilet"]; gs = c["gilet_shade"]; a = c["accent"]; f = c["fern"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="ctT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <path d="M186 448 L220 500 L254 448 Z" fill="{c["skin_shade"]}"/>
    <path d="M182 446 L220 504 L258 446" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linejoin="round"/>
    <path d="M220 504 L220 640" stroke="{sh}" stroke-width="2.5"/>
    <g clip-path="url(#ctT)">
      <path d="M20 640 L20 520 C40 480 100 456 162 446 L184 476 L188 640 Z" fill="{gi}"/>
      <path d="M420 640 L420 520 C400 480 340 456 278 446 L256 476 L252 640 Z" fill="{gi}"/>
      <path d="M162 446 L184 476 L188 640" stroke="{gs}" stroke-width="4" fill="none"/>
      <path d="M278 446 L256 476 L252 640" stroke="{gs}" stroke-width="4" fill="none"/>
      <path d="M190 480 L190 640 M250 480 L250 640" stroke="#8A93A6" stroke-width="2" stroke-dasharray="2 3"/>
      <path d="M40 560 Q100 548 172 560 M268 560 Q340 548 400 560" stroke="{gs}" stroke-width="2.5" fill="none" opacity="0.8"/>
    </g>
    <path d="M162 446 Q170 440 184 444 L188 456 Z M278 446 Q270 440 256 444 L252 456 Z" fill="{gs}"/>
    <path d="M104 470 L150 590" stroke="{a}" stroke-width="6" stroke-linecap="round"/>
    <rect x="118" y="566" width="62" height="40" rx="4" fill="#FFFFFF" transform="rotate(-6 149 586)"/>
    <g transform="rotate(-6 149 586)">
      <rect x="118" y="566" width="62" height="11" rx="4" fill="{f}"/><rect x="118" y="572" width="62" height="5" fill="{f}"/>
      <text x="149" y="574.5" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">QUILLFERN</text>
      <text x="149" y="589" font-family="Inter" font-weight="800" font-size="9" fill="#2B3440" text-anchor="middle" letter-spacing="1">BEA</text>
      <text x="149" y="599" font-family="Inter" font-weight="700" font-size="4.8" fill="#5A6472" text-anchor="middle" letter-spacing="0.6">CARE &amp; SUPPORT</text>
    </g>
    <rect x="344" y="540" width="46" height="34" rx="4" fill="{gs}"/>
    <rect x="356" y="524" width="6" height="24" rx="2" fill="{a}"/><rect x="367" y="528" width="5" height="20" rx="2" fill="#FFFFFF"/>
    {_fern(372, 520, 0.5, f)}"""


def _side_plait(c):
    h = c["hair"]; hl = c["hair_light"]; g = c["grey"]; a = c["accent"]
    # centre-parted hair drawn smoothly back, a silver streak from the parting, one plait over the right shoulder
    top = (f'<path d="M124 302 C110 200 160 140 220 138 C280 140 330 200 316 302 C312 262 300 230 278 210 '
           f'C260 198 238 190 220 186 C202 190 180 198 162 210 C140 230 128 262 124 302 Z" fill="{h}"/>'
           f'<path d="M220 140 L220 186" stroke="{c["skin_shade"]}" stroke-width="2" opacity="0.8"/>'
           f'<path d="M224 144 C250 150 284 176 304 232 C310 250 314 272 315 296" stroke="{g}" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.95"/>'
           f'<path d="M214 146 C186 154 158 180 142 222" stroke="{hl}" stroke-width="4" fill="none" opacity="0.6" stroke-linecap="round"/>'
           f'<path d="M226 190 C252 198 278 212 294 232" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.5" stroke-linecap="round"/>')
    plait = f'<path d="M300 290 Q322 300 324 336" stroke="{h}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    for i in range(8):
        y = 340 + i * 21; x = 326 + (5 if i % 2 else -5) - i * 0.6; w = 17 - i * 0.8
        rot = -28 if i % 2 else 28
        plait += (f'<ellipse cx="{x:.1f}" cy="{y}" rx="{w:.1f}" ry="14" fill="{h}" transform="rotate({rot} {x:.1f} {y})"/>'
                  f'<path d="M{x-w*0.6:.1f} {y-4} Q{x:.1f} {y+3} {x+w*0.6:.1f} {y-4}" stroke="{hl}" stroke-width="2.2" fill="none" opacity="0.6" transform="rotate({rot} {x:.1f} {y})"/>')
    ty = 340 + 8 * 21 - 6
    plait += (f'<rect x="309" y="{ty}" width="22" height="9" rx="4" fill="{a}"/>'
              f'<path d="M312 {ty+9} Q314 {ty+26} 320 {ty+30} Q326 {ty+26} 328 {ty+9} Z" fill="{h}"/>'
              f'<path d="M318 {ty+12} L319 {ty+26}" stroke="{hl}" stroke-width="1.5" opacity="0.6"/>')
    return top + plait


def _flame(x, y, k=1.0, col="#F29A2E", core="#F7D154"):
    """Small stylised flame icon, base centred at x, y."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 C-12 0 -14 -12 -8 -20 C-6 -14 -2 -14 -2 -18 C-2 -26 4 -30 2 -38 C12 -30 14 -18 10 -10 C12 -12 13 -14 13 -16 C18 -8 12 0 0 0 Z" fill="{col}"/>'
            f'<path d="M0 0 C-6 0 -7 -6 -3 -11 C-2 -8 1 -8 1 -11 C6 -7 6 0 0 0 Z" fill="{core}"/></g>')


def _fire_station_mess(c):
    a = c["accent"]; o = c["outfit"]; fl = c["flame"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.16"/>'
    # internal window onto the appliance bay: an unbranded red fire engine in front of a roller door (top left)
    win = ('<rect x="6" y="20" width="150" height="150" rx="4" fill="#FFFFFF"/>'
           '<defs><clipPath id="fsW"><rect x="12" y="26" width="138" height="138" rx="2"/></clipPath></defs>'
           '<g clip-path="url(#fsW)"><rect x="12" y="26" width="138" height="138" fill="#C9CFD6"/>'
           + ''.join(f'<path d="M12 {y} L150 {y}" stroke="#AEB6C0" stroke-width="2"/>' for y in range(32, 120, 7)) +
           '<rect x="12" y="120" width="138" height="44" fill="#8E949C"/><path d="M12 150 L150 150" stroke="#F2C94C" stroke-width="3" stroke-dasharray="10 8"/>'
           # engine: body, cab on the right, ladder on the roof, lockers, wheels
           f'<rect x="18" y="84" width="96" height="50" rx="3" fill="{a}"/>'
           f'<path d="M114 134 L114 90 Q114 84 120 84 L136 84 Q146 86 148 100 L150 134 Z" fill="{a}"/>'
           '<path d="M122 90 L138 90 Q143 92 144 104 L122 104 Z" fill="#D8ECF4"/>'
           '<rect x="18" y="120" width="132" height="5" fill="#F2F0EA"/>'
           + ''.join(f'<rect x="{x}" y="92" width="20" height="24" rx="2" fill="#B8352A"/><path d="M{x+3} {96+i%2} L{x+17} {96+i%2}" stroke="#E9E4DA" stroke-width="1" opacity="0.6"/>' for i, x in enumerate((24, 47, 70, 93 - 1)) if x < 110) +
           '<rect x="20" y="74" width="92" height="6" rx="2" fill="#C9CED4"/>'
           + ''.join(f'<path d="M{x} 74 L{x} 80" stroke="#8E949C" stroke-width="1.5"/>' for x in range(26, 112, 9)) +
           '<rect x="118" y="78" width="22" height="6" rx="2" fill="#3B6FD9"/>'
           '<circle cx="40" cy="136" r="9" fill="#2B2F36"/><circle cx="40" cy="136" r="3.5" fill="#9AA0A8"/>'
           '<circle cx="128" cy="136" r="9" fill="#2B2F36"/><circle cx="128" cy="136" r="3.5" fill="#9AA0A8"/></g>'
           '<rect x="0" y="166" width="162" height="8" rx="2" fill="#B9AC96"/>')
    # station sign above the head, kept high and small
    sign = (f'<rect x="170" y="22" width="132" height="26" rx="5" fill="{a}"/>' + _flame(186, 44, 0.5, fl, "#F7D154") +
            '<text x="244" y="39" font-family="Inter" font-weight="800" font-size="8" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">FALLOWMERE</text>'
            '<text x="236" y="58" font-family="Inter" font-weight="700" font-size="6" fill="#4A3F36" text-anchor="middle" letter-spacing="1.5">FIRE STATION · BLUE WATCH</text>')
    # watch board for the day shift (top right): the episode's slots, three done
    board = ('<rect x="316" y="22" width="118" height="140" rx="4" fill="#FFFFFF" stroke="#A9B2B8" stroke-width="3"/>'
             '<rect x="316" y="22" width="118" height="16" rx="4" fill="#2F5DA8"/>'
             '<text x="375" y="33.5" font-family="Inter" font-weight="800" font-size="7" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">BLUE WATCH · DAY</text>')
    for i, (t, done) in enumerate((("ROLL CALL", True), ("DRILL YARD", True), ("MESS ROOM", True), ("SCHOOL VISIT", False), ("LEAFLETS", False), ("OFFICE", False), ("NIGHT WATCH", False))):
        y = 54 + i * 14.5
        board += (f'<circle cx="331" cy="{y-2.5}" r="5" fill="{o if done else "#FFFFFF"}" stroke="{o}" stroke-width="1.5"/>'
                  f'<text x="331" y="{y}" font-family="Inter" font-weight="800" font-size="5.4" fill="{"#FFFFFF" if done else o}" text-anchor="middle">{i+1}</text>'
                  f'<text x="341" y="{y}" font-family="Inter" font-weight="700" font-size="6.3" fill="#2B3440">{t}</text>')
        if done:
            board += f'<path d="M412 {y-4} L415 {y-1} L421 {y-8}" stroke="#3E8E6E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    # cork board under the watch board: AI rules notes
    notice = ('<rect x="344" y="170" width="90" height="70" rx="3" fill="#C99C6B"/><rect x="349" y="175" width="80" height="60" fill="#D9B48A"/>'
              '<rect x="354" y="179" width="70" height="30" fill="#FFF3B0" transform="rotate(-2 389 194)"/>'
              '<text x="389" y="189" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle" transform="rotate(-2 389 194)">AI = ADMIN</text>'
              '<text x="389" y="197.5" font-family="Inter" font-weight="800" font-size="5.2" fill="#2B3440" text-anchor="middle" transform="rotate(-2 389 194)">&amp; STUDY</text>'
              f'<text x="389" y="205.5" font-family="Inter" font-weight="800" font-size="4.6" fill="{a}" text-anchor="middle" transform="rotate(-2 389 194)">NEVER INCIDENTS</text>'
              '<rect x="360" y="212" width="56" height="19" fill="#CDE8F5" transform="rotate(3 388 221)"/>'
              '<text x="388" y="220" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(3 388 221)">NO INCIDENT</text>'
              '<text x="388" y="227.5" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(3 388 221)">DATA IN CHATBOTS</text>'
              f'<circle cx="389" cy="179" r="2.5" fill="{a}"/><circle cx="388" cy="212" r="2.2" fill="#2F5DA8"/>')
    # school-visit poster on the left wall under the window
    poster = ('<rect x="14" y="180" width="84" height="54" rx="3" fill="#FFFFFF" stroke="#C9BBA6" stroke-width="2"/>'
              '<circle cx="34" cy="202" r="12" fill="#EDEFF2" stroke="#9AA3AE" stroke-width="2"/><circle cx="34" cy="202" r="4" fill="#D8432F"/>'
              '<text x="70" y="196" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle">TEST</text>'
              '<text x="70" y="204" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle">YOUR</text>'
              f'<text x="70" y="212" font-family="Inter" font-weight="800" font-size="6" fill="{a}" text-anchor="middle">ALARM</text>'
              '<text x="56" y="227" font-family="Inter" font-weight="700" font-size="4.6" fill="#5A6472" text-anchor="middle" letter-spacing="0.6">SCHOOL VISIT · YEAR 2</text>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#CFC3AE"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#B3A68F"/>')
    # on the desk: a generic white helmet (left), study notebook, mug and phone (right)
    stuff = ('<path d="M22 276 C22 250 44 240 62 240 C80 240 102 250 102 276 Z" fill="#F4F2EC"/>'
             '<path d="M14 276 Q62 270 110 276 L110 282 Q62 276 14 282 Z" fill="#E2DED4"/>'
             '<path d="M62 242 L62 272" stroke="#D9D4C8" stroke-width="4"/>'
             '<path d="M32 262 Q62 254 92 262" stroke="#C9CED4" stroke-width="4" fill="none"/>'
             f'<path d="M32 262 Q62 254 92 262" stroke="{c["flame"]}" stroke-width="1.6" fill="none" opacity="0.9"/>'
             '<g transform="rotate(6 172 266)"><rect x="140" y="250" width="56" height="34" rx="3" fill="#2F5DA8"/>'
             '<text x="168" y="262" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle">PROMOTION</text>'
             '<text x="168" y="270" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle">STUDY</text>'
             '<text x="168" y="278" font-family="Inter" font-weight="700" font-size="4.2" fill="#CDE8F5" text-anchor="middle">MY NOTES</text></g>'
             f'<rect x="352" y="250" width="26" height="30" rx="4" fill="{a}"/><path d="M378 256 Q390 258 388 268 Q386 276 378 274" stroke="{a}" stroke-width="4" fill="none"/>'
             + _flame(365, 274, 0.3, "#FFFFFF", "#FFFFFF") +
             '<path d="M358 244 Q360 236 356 230 M368 244 Q370 236 366 230" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.7" stroke-linecap="round"/>'
             '<rect x="398" y="256" width="20" height="34" rx="4" fill="#2B3440" transform="rotate(12 408 273)"/>'
             '<rect x="401" y="260" width="14" height="24" rx="2" fill="#B9DCEB" transform="rotate(12 408 273)"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><rect x="0" y="262" width="{PW}" height="8" fill="{a}" opacity="0.55"/>{glow}{win}{sign}{board}{notice}{poster}{desk}{stuff}"""


def _station_fleece(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; t = c["tee"]; fl = c["flame"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="sfT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#sfT)">
      <path d="M40 520 Q110 478 172 470 M400 520 Q330 478 268 470" stroke="{a}" stroke-width="5" fill="none" opacity="0.9"/>
      <path d="M60 600 L60 640 M380 600 L380 640" stroke="{sh}" stroke-width="3"/>
      <path d="M100 530 Q104 600 100 640 M340 530 Q336 600 340 640" stroke="{sh}" stroke-width="3" fill="none" opacity="0.7"/>
    </g>
    <path d="M190 446 L220 486 L250 446 Z" fill="{t}"/>
    <path d="M168 446 Q178 432 200 440 L220 488 L240 440 Q262 432 272 446 L262 470 L240 456 L220 500 L200 456 L178 470 Z" fill="{sh}"/>
    <path d="M220 488 L220 560" stroke="#C9CED4" stroke-width="3"/>
    <rect x="216" y="552" width="8" height="16" rx="2" fill="#C9CED4"/>
    <rect x="98" y="500" width="70" height="24" rx="4" fill="{a}"/>
    <text x="133" y="516.5" font-family="Inter" font-weight="800" font-size="11" fill="#FFFFFF" text-anchor="middle" letter-spacing="2">RHYS</text>
    <path d="M296 494 L338 494 L338 522 Q338 540 317 548 Q296 540 296 522 Z" fill="{sh}" stroke="#C9CED4" stroke-width="2"/>
    {_flame(317, 536, 0.5, fl, "#F7D154")}
    <text x="317" y="505" font-family="Inter" font-weight="800" font-size="4.3" fill="#E9E4DA" text-anchor="middle" letter-spacing="0.3">FALLOWMERE</text>
    <rect x="60" y="560" width="30" height="40" rx="4" fill="{sh}" transform="rotate(-10 75 580)"/>
    <rect x="68" y="546" width="5" height="20" rx="2" fill="#F2F0EA" transform="rotate(-10 75 580)"/>
    <rect x="77" y="550" width="5" height="16" rx="2" fill="{fl}" transform="rotate(-10 75 580)"/>"""


def _buzz_lineup(c):
    h = c["hair"]; hl = c["hair_light"]
    # very short buzz with a crisp line-up at the forehead and temples, a faded lower edge and a shaved side-part line
    top = (f'<path d="M126 282 C112 196 164 152 222 150 C282 152 332 196 314 282 C312 262 306 246 298 236 L294 220 '
           f'C288 210 276 204 262 202 L178 202 C164 204 152 210 146 220 L142 236 C134 246 128 262 126 282 Z" fill="{h}"/>'
           f'<path d="M126 282 C124 262 126 246 132 232 L142 236 C134 250 130 266 130 284 Z M314 282 C316 262 314 246 308 232 L298 236 C306 250 310 266 310 284 Z" fill="{hl}" opacity="0.7"/>'
           f'<path d="M168 168 Q176 184 180 200" stroke="{c["skin_shade"]}" stroke-width="2.5" fill="none" opacity="0.9" stroke-linecap="round"/>'
           + ''.join(f'<circle cx="{x}" cy="{y}" r="1.4" fill="{hl}" opacity="0.8"/>' for x, y in ((196, 170), (214, 164), (232, 166), (250, 172), (268, 180), (206, 186), (226, 182), (246, 188), (186, 180), (280, 192)))
           + f'<path d="M200 160 C214 156 236 156 252 162" stroke="#FFFFFF" stroke-width="3" fill="none" opacity="0.12" stroke-linecap="round"/>')
    return top


def _house_key(x, y, k=1.0, col="#E0A030"):
    """Small house-shaped key-fob icon, centred at x, y."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-10 0 L0 -10 L10 0 L10 10 L-10 10 Z" fill="{col}"/>'
            f'<rect x="-3" y="3" width="6" height="7" fill="#FFFFFF" opacity="0.8"/></g>')


def _lettings_office(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.18"/>'
    # window onto the made-up block of flats, Haldane Court (top left)
    win = ('<rect x="6" y="20" width="150" height="150" rx="4" fill="#FFFFFF"/>'
           '<defs><clipPath id="loW"><rect x="12" y="26" width="138" height="138" rx="2"/></clipPath></defs>'
           '<g clip-path="url(#loW)"><rect x="12" y="26" width="138" height="138" fill="#BFDDF0"/>'
           '<circle cx="132" cy="44" r="10" fill="#FFF4C2"/>'
           '<rect x="22" y="50" width="104" height="114" fill="#B5654A"/><rect x="22" y="46" width="104" height="6" fill="#8E4B37"/>'
           + ''.join(f'<path d="M22 {y} L126 {y}" stroke="#A35940" stroke-width="1" opacity="0.6"/>' for y in range(58, 164, 6))
           + ''.join(f'<rect x="{x}" y="{y}" width="14" height="16" fill="{"#F7E08A" if (x, y) == (51, 84) else "#DCEBF5"}" stroke="#F2EEE6" stroke-width="2"/>'
                     for y in (60, 84, 108) for x in (30, 51, 80, 101))
           + '<rect x="62" y="132" width="24" height="32" fill="#3E5C76"/><rect x="58" y="128" width="32" height="5" fill="#F2EEE6"/>'
           '<rect x="42" y="117" width="64" height="9" fill="#F2EEE6"/>'
           '<text x="74" y="124" font-family="Inter" font-weight="800" font-size="5.2" fill="#3E3A36" text-anchor="middle" letter-spacing="0.8">HALDANE COURT</text>'
           '<rect x="126" y="120" width="24" height="44" fill="#7FA36E"/><circle cx="138" cy="116" r="12" fill="#6E9460"/>'
           '<rect x="12" y="158" width="138" height="6" fill="#9AA0A6"/></g>'
           '<rect x="0" y="166" width="162" height="8" rx="2" fill="#AEB5BC"/>')
    # company sign above the head, high and small
    sign = (f'<rect x="170" y="22" width="132" height="26" rx="5" fill="{o}"/>' + _house_key(186, 34, 0.8, a) +
            '<text x="244" y="39" font-family="Inter" font-weight="800" font-size="8.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">MARLOW</text>'
            '<text x="236" y="58" font-family="Inter" font-weight="700" font-size="6" fill="#3E4650" text-anchor="middle" letter-spacing="1.6">LETTINGS · PROPERTY TEAM</text>')
    # the week board (top right): the episode's days, three done
    board = ('<rect x="316" y="22" width="118" height="140" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="3"/>'
             f'<rect x="316" y="22" width="118" height="16" rx="4" fill="{a}"/>'
             '<text x="375" y="33.5" font-family="Inter" font-weight="800" font-size="6.6" fill="#2B3440" text-anchor="middle" letter-spacing="0.8">HALDANE · THIS WEEK</text>')
    for i, (d, t, done) in enumerate((("MON", "INBOX", True), ("MON", "THE LEAK", True), ("TUE", "INSPECTION", True), ("WED", "EMPTY FLAT", False),
                                      ("THU", "PAPERWORK", False), ("FRI", "OWNERS' REPORT", False))):
        y = 56 + i * 17
        board += (f'<rect x="322" y="{y-8}" width="20" height="11" rx="2" fill="{o if done else "#E6EAEE"}"/>'
                  f'<text x="332" y="{y}" font-family="Inter" font-weight="800" font-size="5.2" fill="{"#FFFFFF" if done else o}" text-anchor="middle">{d}</text>'
                  f'<text x="347" y="{y}" font-family="Inter" font-weight="700" font-size="6.2" fill="#2B3440">{t.replace(chr(39), "&#39;")}</text>')
        if done:
            board += f'<path d="M418 {y-4} L421 {y-1} L427 {y-8}" stroke="#3E8E6E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    # key cabinet with numbered hooks and coloured tags (right, under the board)
    keys = ('<rect x="340" y="172" width="94" height="72" rx="4" fill="#8A6A4A"/><rect x="345" y="177" width="84" height="62" rx="2" fill="#F4EFE6"/>'
            '<text x="387" y="186" font-family="Inter" font-weight="800" font-size="5" fill="#5A4632" text-anchor="middle" letter-spacing="1">KEYS · SIGN OUT</text>')
    tags = ("#D9534F", "#3E8E6E", "#2F5DA8", "#E0A030", "#8E5BA8", "#3E8E6E", "#D9534F", "#2F5DA8")
    for i, col in enumerate(tags):
        x = 355 + (i % 4) * 21; y = 196 + (i // 4) * 22
        if i == 5:   # one key signed out: empty hook
            keys += f'<circle cx="{x}" cy="{y-3}" r="1.6" fill="#7A7A7A"/>'
            continue
        keys += (f'<circle cx="{x}" cy="{y-3}" r="1.6" fill="#7A7A7A"/><circle cx="{x}" cy="{y+2}" r="3" fill="none" stroke="#9AA0A6" stroke-width="1.4"/>'
                 f'<rect x="{x-2}" y="{y+4}" width="4" height="8" rx="1" fill="#B8BCC2"/><rect x="{x-6}" y="{y+5}" width="5" height="8" rx="1" fill="{col}" transform="rotate(12 {x-3} {y+9})"/>'
                 f'<text x="{x+7}" y="{y-1}" font-family="Inter" font-weight="700" font-size="4" fill="#5A4632">{i+1}</text>')
    # sticky notes on the left wall under the window
    notes = ('<rect x="10" y="180" width="54" height="34" fill="#FFF3B0" transform="rotate(-3 37 197)"/>'
             '<text x="37" y="191" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(-3 37 197)">TENANT DATA</text>'
             '<text x="37" y="199" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(-3 37 197)">APPROVED</text>'
             '<text x="37" y="207" font-family="Inter" font-weight="800" font-size="4.8" fill="#B5462E" text-anchor="middle" transform="rotate(-3 37 197)">TOOLS ONLY</text>'
             '<rect x="66" y="182" width="48" height="32" fill="#CDE8F5" transform="rotate(4 90 198)"/>'
             '<text x="90" y="193" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(4 90 198)">RULES?</text>'
             '<text x="90" y="201" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle" transform="rotate(4 90 198)">GOV.UK +</text>'
             '<text x="90" y="209" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle" transform="rotate(4 90 198)">ADVISER</text>'
             f'<circle cx="37" cy="183" r="2.4" fill="{a}"/><circle cx="90" cy="185" r="2.2" fill="#2F5DA8"/>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#C9B8A0"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#A99680"/>')
    # on the desk: inspection clipboard (left), tape measure, mug and phone (right)
    stuff = ('<g transform="rotate(-5 66 262)"><rect x="34" y="236" width="64" height="48" rx="3" fill="#8A6A4A"/>'
             '<rect x="38" y="242" width="56" height="42" fill="#FFFFFF"/><rect x="56" y="232" width="20" height="9" rx="2" fill="#9AA0A6"/>'
             '<text x="66" y="250" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">FLAT 12 · INSPECTION</text>'
             + ''.join(f'<rect x="42" y="{y}" width="4" height="4" fill="none" stroke="#5A6472" stroke-width="0.8"/><path d="M50 {y+3} L{86 - (y % 7)} {y+3}" stroke="#9AA3AE" stroke-width="1.4"/>' for y in (255, 262, 269, 276))
             + ''.join(f'<path d="M42.5 {y+2} L44 {y+3.5} L46.5 {y}" stroke="#3E8E6E" stroke-width="1" fill="none"/>' for y in (255, 262)) + '</g>'
             f'<rect x="352" y="250" width="26" height="30" rx="4" fill="{o}"/><path d="M378 256 Q390 258 388 268 Q386 276 378 274" stroke="{o}" stroke-width="4" fill="none"/>'
             + _house_key(365, 263, 0.45, a) +
             '<path d="M358 244 Q360 236 356 230 M368 244 Q370 236 366 230" stroke="#FFFFFF" stroke-width="2" fill="none" opacity="0.7" stroke-linecap="round"/>'
             '<rect x="398" y="256" width="20" height="34" rx="4" fill="#2B3440" transform="rotate(12 408 273)"/>'
             '<rect x="401" y="260" width="14" height="24" rx="2" fill="#B9DCEB" transform="rotate(12 408 273)"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><rect x="0" y="262" width="{PW}" height="8" fill="{o}" opacity="0.5"/>{glow}{win}{sign}{board}{keys}{notes}{desk}{stuff}"""


def _quilted_jacket_keys(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; s = c["shirt"]; co = c["collar"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    quilt = ''.join(f'<path d="M{x} 440 L{x+220} 660" stroke="{sh}" stroke-width="2.2" opacity="0.8"/><path d="M{x+220} 440 L{x} 660" stroke="{sh}" stroke-width="2.2" opacity="0.8"/>'
                    for x in range(-200, 460, 34))
    return f"""
    <defs><clipPath id="qjT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#qjT)">{quilt}
      <path d="M60 600 L60 640 M380 600 L380 640" stroke="{sh}" stroke-width="3"/>
    </g>
    <path d="M186 446 L220 500 L254 446 Z" fill="{s}"/>
    <path d="M194 446 L206 470 L220 456 Z M246 446 L234 470 L220 456 Z" fill="#E6EFF8" stroke="#A9BCCD" stroke-width="1.2"/>
    <path d="M220 500 L220 640" stroke="{sh}" stroke-width="4"/>
    <path d="M168 444 Q182 430 202 438 L218 500 L196 470 L176 476 Z" fill="{co}"/>
    <path d="M272 444 Q258 430 238 438 L222 500 L244 470 L264 476 Z" fill="{co}"/>
    <path d="M176 448 L196 466 M264 448 L244 466" stroke="#A47A48" stroke-width="1.2" opacity="0.7"/>
    <rect x="94" y="500" width="76" height="34" rx="4" fill="#FFFFFF"/>
    <rect x="94" y="500" width="76" height="10" rx="4" fill="{a}"/>
    <text x="132" y="508" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle" letter-spacing="1">MARLOW</text>
    <text x="132" y="522" font-family="Inter" font-weight="800" font-size="10" fill="#2B3440" text-anchor="middle" letter-spacing="1.5">IDRIS</text>
    <text x="132" y="530" font-family="Inter" font-weight="700" font-size="4.6" fill="#5A6472" text-anchor="middle" letter-spacing="0.6">PROPERTY MANAGER</text>
    <rect x="126" y="490" width="12" height="12" rx="2" fill="#9AA0A6"/>
    <rect x="284" y="536" width="60" height="44" rx="5" fill="{sh}"/><path d="M284 546 L344 546" stroke="{o}" stroke-width="2"/>
    <path d="M300 528 Q300 520 306 520 Q312 520 312 528 L312 540 Q312 546 306 546 Q300 546 300 540 Z" fill="none" stroke="#C9CED4" stroke-width="3"/>
    <circle cx="306" cy="556" r="7" fill="none" stroke="#C9CED4" stroke-width="2.4"/>
    <g transform="rotate(14 300 566)"><rect x="296" y="560" width="6" height="20" rx="1.5" fill="#D6C27A"/><path d="M302 572 L306 572 M302 576 L305 576" stroke="#D6C27A" stroke-width="2"/></g>
    <g transform="rotate(-18 312 566)"><rect x="309" y="560" width="6" height="18" rx="1.5" fill="#B8BCC2"/><path d="M315 570 L319 570" stroke="#B8BCC2" stroke-width="2"/></g>
    <rect x="316" y="560" width="12" height="16" rx="2" fill="{a}" transform="rotate(-30 322 568)"/>
    <text x="322" y="571" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" transform="rotate(-30 322 568)">12</text>"""


def _textured_quiff_grey(c):
    h = c["hair"]; hl = c["hair_light"]; gr = c["hair_grey"]
    # short faded sides with grey at the temples; a textured top pushed up and back, a little to the viewer's left
    top = (f'<path d="M128 276 C118 214 140 168 176 150 C190 132 226 124 254 134 C294 146 324 190 314 274 '
           f'C310 250 304 234 296 224 C284 208 262 200 238 200 C214 198 190 202 170 210 C152 218 138 236 134 256 Z" fill="{h}"/>'
           f'<path d="M150 186 C160 150 196 128 236 130 C214 140 196 154 186 176 C176 166 162 172 150 186 Z" fill="{hl}" opacity="0.8"/>')
    temples = (f'<path d="M128 276 C124 256 128 238 138 224 C142 240 142 258 140 286 C134 286 130 282 128 276 Z" fill="{gr}" opacity="0.9"/>'
               f'<path d="M314 274 C318 256 314 238 304 224 C300 240 300 258 302 286 C308 286 312 282 314 274 Z" fill="{gr}" opacity="0.9"/>')
    strands = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.75"/>' for d in (
        "M172 196 C180 172 200 154 226 146", "M204 192 C214 168 236 152 262 150", "M240 194 C254 176 276 170 296 184", "M160 214 C168 196 184 184 200 178"))
    greys = ''.join(f'<path d="{d}" stroke="{gr}" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.85"/>' for d in (
        "M190 182 C198 164 214 152 232 148", "M256 172 C270 170 286 178 298 194", "M222 192 C232 176 248 166 264 164"))
    return top + temples + strands + greys


def _vase(x, y, k=1.0, col="#3E7C8C", sprig="#6E9460"):
    """Small ceramic vase with a sprig (Tessendale homeware motif), base centred at x, y."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M0 -30 L-4 -44 M0 -30 L6 -42 M0 -30 L1 -48" stroke="{sprig}" stroke-width="2" stroke-linecap="round"/>'
            f'<circle cx="-4" cy="-44" r="3" fill="{sprig}"/><circle cx="6" cy="-42" r="3" fill="{sprig}"/><circle cx="1" cy="-48" r="3" fill="{sprig}"/>'
            f'<path d="M-5 -30 L5 -30 L6 -24 Q14 -16 12 -6 Q10 0 0 0 Q-10 0 -12 -6 Q-14 -16 -6 -24 Z" fill="{col}"/>'
            f'<path d="M-9 -12 Q0 -8 9 -12" stroke="#FFFFFF" stroke-width="1.4" fill="none" opacity="0.6"/></g>')


def _review_nook(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.2"/>'
    # FRIDAY WINS corkboard (top left): one sticky note per week, all made up
    cork = ('<rect x="6" y="20" width="150" height="148" rx="4" fill="#8A6A4A"/><rect x="12" y="26" width="138" height="136" rx="2" fill="#D2AE7E"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#B8925F"/>' for x, y in ((20, 60), (60, 34), (140, 70), (30, 150), (120, 150), (90, 100), (16, 110)))
            + '<rect x="30" y="30" width="102" height="16" rx="2" fill="#FFFFFF"/>'
            '<text x="81" y="41.5" font-family="Inter" font-weight="800" font-size="7.4" fill="#2B3440" text-anchor="middle" letter-spacing="1.2">FRIDAY WINS</text>')
    stickies = (("#FFF3B0", 18, 54, -4, ("RETURNS", "GUIDE LIVE")), ("#CDE8F5", 82, 54, 3, ("TRAINED", "TWO NEW")),
                ("#F8D0C8", 18, 104, 2, ("WEEKEND", "COVER FIX")), ("#D6EED0", 82, 104, -3, ("MACROS", "TIDIED")))
    for col, x, y, r, (l1, l2) in stickies:
        cx = x + 28; cy = y + 22
        cork += (f'<g transform="rotate({r} {cx} {cy})"><rect x="{x}" y="{y}" width="56" height="44" fill="{col}"/>'
                 f'<text x="{cx}" y="{y+11}" font-family="Inter" font-weight="700" font-size="4.4" fill="#5A6472" text-anchor="middle">FRI</text>'
                 f'<text x="{cx}" y="{y+24}" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle">{l1}</text>'
                 f'<text x="{cx}" y="{y+33}" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle">{l2}</text></g>'
                 f'<circle cx="{cx}" cy="{y+3}" r="2.4" fill="{o}"/>')
    # company sign above the head, high and small
    sign = (f'<rect x="170" y="22" width="132" height="26" rx="5" fill="{a}"/>' + _vase(186, 44, 0.42, "#F2E6D0", "#F2E6D0") +
            '<text x="246" y="39" font-family="Inter" font-weight="800" font-size="8.5" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.4">TESSENDALE</text>'
            '<text x="236" y="58" font-family="Inter" font-weight="700" font-size="6" fill="#3E4650" text-anchor="middle" letter-spacing="1.6">CUSTOMER OPERATIONS</text>')
    # the review folder's index card (top right): the episode's tabs, three done
    card = ('<rect x="316" y="22" width="118" height="140" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="3"/>'
            f'<rect x="316" y="22" width="118" height="16" rx="4" fill="{o}"/>'
            '<text x="375" y="33.5" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">MY REVIEW FOLDER</text>')
    tabcols = ("#E8B04A", "#3E7C8C", "#B5573A", "#7A5EA8", "#4E8B5A", "#2F5DA8")
    for i, (t, done) in enumerate((("WINS", True), ("EVIDENCE", True), ("SELF-REVIEW", True), ("REHEARSE", False), ("FEEDBACK", False), ("GOALS", False))):
        y = 56 + i * 17
        card += (f'<rect x="322" y="{y-8}" width="16" height="11" rx="2" fill="{tabcols[i]}"/>'
                 f'<text x="330" y="{y}" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle">{i+1}</text>'
                 f'<text x="344" y="{y}" font-family="Inter" font-weight="700" font-size="6.4" fill="#2B3440">{t}</text>')
        if done:
            card += f'<path d="M418 {y-4} L421 {y-1} L427 {y-8}" stroke="#3E8E6E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    # wall calendar with the review day ringed (right, under the card)
    cal = ('<rect x="344" y="172" width="90" height="74" rx="3" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="2"/>'
           f'<rect x="344" y="172" width="90" height="14" rx="3" fill="{a}"/>'
           '<text x="389" y="182" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1">REVIEW MONTH</text>')
    for r in range(3):
        for k in range(6):
            x = 352 + k * 14; y = 196 + r * 12
            cal += f'<rect x="{x-4}" y="{y-5}" width="8" height="7" rx="1" fill="#E6EAEE"/>'
    cal += (f'<circle cx="380" cy="208" r="7" fill="none" stroke="{o}" stroke-width="2"/>'
            f'<text x="389" y="236" font-family="Inter" font-weight="800" font-size="4.6" fill="{o}" text-anchor="middle">TALK WITH MARISOL</text>')
    # sticky notes on the left wall under the corkboard
    notes = ('<rect x="10" y="180" width="54" height="34" fill="#FFF3B0" transform="rotate(-3 37 197)"/>'
             '<text x="37" y="193" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" transform="rotate(-3 37 197)">FACTS,</text>'
             '<text x="37" y="203" font-family="Inter" font-weight="800" font-size="5" fill="#B5462E" text-anchor="middle" transform="rotate(-3 37 197)">NOT FLUFF</text>'
             '<rect x="70" y="182" width="50" height="32" fill="#CDE8F5" transform="rotate(4 95 198)"/>'
             '<text x="95" y="194" font-family="Inter" font-weight="800" font-size="4.8" fill="#2B3440" text-anchor="middle" transform="rotate(4 95 198)">AI POLICY?</text>'
             '<text x="95" y="204" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" transform="rotate(4 95 198)">CHECK FIRST</text>'
             f'<circle cx="37" cy="183" r="2.4" fill="{o}"/><circle cx="95" cy="185" r="2.2" fill="#2F5DA8"/>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#CDBBA2"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#AD9A82"/>')
    # on the desk: the review binder with coloured tab dividers (left); vase and mug (right)
    binder = ('<g transform="rotate(-4 70 258)"><rect x="28" y="232" width="84" height="52" rx="4" fill="#2B3440"/>'
              '<rect x="34" y="236" width="74" height="46" rx="2" fill="#3A4656"/>'
              + ''.join(f'<rect x="{40 + i*11}" y="226" width="9" height="12" rx="2" fill="{col}"/>' for i, col in enumerate(tabcols))
              + '<rect x="44" y="248" width="54" height="20" rx="2" fill="#FFFFFF"/>'
              '<text x="71" y="256.5" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" letter-spacing="0.6">REVIEW</text>'
              '<text x="71" y="264.5" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" letter-spacing="0.6">FOLDER</text></g>')
    right = (_vase(416, 284, 0.9, a) +
             f'<rect x="350" y="256" width="24" height="28" rx="4" fill="#F2E6D0"/><path d="M374 262 Q385 264 383 272 Q381 280 374 278" stroke="#F2E6D0" stroke-width="4" fill="none"/>'
             f'<rect x="350" y="266" width="24" height="4" fill="{o}"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/><rect x="0" y="262" width="{PW}" height="8" fill="{a}" opacity="0.45"/>{glow}{cork}{sign}{card}{cal}{notes}{desk}{binder}{right}"""


def _knit_polo(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    ribs = ''.join(f'<path d="M0 {y} L440 {y}" stroke="{sh}" stroke-width="1.6" opacity="0.55"/>' for y in range(452, 640, 7))
    return f"""
    <defs><clipPath id="kpT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#kpT)">{ribs}
      <path d="M34 612 L406 612" stroke="{sh}" stroke-width="10"/>
      <path d="M200 452 L200 536 L240 536 L240 452 Z" fill="{sh}" opacity="0.6"/>
    </g>
    <path d="M196 450 L220 500 L244 450 Z" fill="{c["skin_shade"]}"/>
    <path d="M204 452 L220 486 L236 452" fill="{c["skin"]}" opacity="0.6"/>
    <path d="M168 444 Q190 436 206 448 L222 500 L196 478 L170 488 Z" fill="{sh}"/>
    <path d="M272 444 Q250 436 234 448 L218 500 L244 478 L270 488 Z" fill="{sh}"/>
    <path d="M172 450 L198 472 M268 450 L242 472" stroke="{o}" stroke-width="1.4" opacity="0.8"/>
    {''.join(f'<circle cx="220" cy="{y}" r="3.4" fill="#F2E6D0"/><circle cx="220" cy="{y}" r="1" fill="{sh}"/>' for y in (508, 522))}
    <circle cx="140" cy="512" r="13" fill="#F2E6D0"/><circle cx="140" cy="512" r="10" fill="{a}"/>
    <text x="140" y="516" font-family="Inter" font-weight="800" font-size="10" fill="#FFFFFF" text-anchor="middle">T</text>
    <rect x="284" y="524" width="52" height="40" rx="3" fill="{sh}"/><path d="M284 532 L336 532" stroke="{o}" stroke-width="2"/>
    <rect x="296" y="508" width="6" height="26" rx="2" fill="#2B3440"/><rect x="296" y="508" width="6" height="5" rx="1" fill="#C9CED4"/>
    <rect x="308" y="512" width="12" height="22" rx="1.5" fill="{c["knot_band"]}"/>
    <path d="M310 518 L318 518 M310 523 L318 523 M310 528 L316 528" stroke="#FFFFFF" stroke-width="1.2" opacity="0.8"/>"""


def _top_knot_undercut(c):
    h = c["hair"]; hl = c["hair_light"]; band = c["knot_band"]
    # short faded undercut sides; longer top swept straight back into a small knot on the crown
    fade = (f'<path d="M128 276 C122 254 122 230 132 212 C142 222 142 250 140 278 Z M312 276 C318 254 318 230 308 212 C298 222 298 250 300 278 Z" fill="{h}" opacity="0.85"/>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="{hl}" opacity="0.9"/>' for x, y in ((132, 230), (135, 246), (133, 262), (308, 230), (305, 246), (307, 262))))
    knot = (f'<ellipse cx="222" cy="132" rx="30" ry="24" fill="{h}"/>'
            f'<path d="M200 128 Q222 112 244 128 M204 140 Q222 128 240 140" stroke="{hl}" stroke-width="3" fill="none" opacity="0.8" stroke-linecap="round"/>'
            f'<rect x="200" y="148" width="44" height="9" rx="4" fill="{band}"/>')
    top = (f'<path d="M134 236 C128 186 170 150 222 150 C274 150 316 186 306 236 C298 220 286 212 270 208 '
           f'C252 204 236 204 222 206 C206 204 188 204 170 208 C154 212 142 220 134 236 Z" fill="{h}"/>')
    strands = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.75"/>' for d in (
        "M170 206 C176 184 196 164 214 156", "M200 204 C204 184 212 166 220 156", "M244 204 C240 184 232 166 226 156",
        "M274 206 C268 184 250 166 232 156", "M152 220 C156 200 170 182 190 170", "M292 220 C288 200 274 182 254 170"))
    return fade + knot + top + strands


def _lecturer_office(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.2"/>'
    # framed river-basin map (top left): a made-up catchment with a dashed watershed and a city on the river
    rmap = ('<rect x="8" y="20" width="112" height="86" rx="3" fill="#6B4A32"/><rect x="14" y="26" width="100" height="74" fill="#F4EFE2"/>'
            '<path d="M18 34 C40 28 70 30 96 36 C110 50 110 74 100 92 C76 98 44 98 22 90 C16 72 16 50 18 34 Z" fill="#DDE8C8" stroke="#8A7A5A" stroke-width="1.2" stroke-dasharray="3 2"/>'
            '<path d="M30 40 C40 52 46 56 58 60 M92 42 C82 52 72 56 58 60 M58 60 C60 70 66 78 70 94" stroke="#3E86B8" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            '<path d="M44 82 C52 76 58 70 62 66" stroke="#3E86B8" stroke-width="1.4" fill="none"/>'
            '<rect x="62" y="74" width="16" height="12" fill="#C8643E" opacity="0.85"/>'
            '<text x="64" y="104" font-family="Inter" font-weight="800" font-size="0" fill="#000"> </text>'
            '<rect x="22" y="88" width="62" height="9" fill="#FFFFFF" opacity="0.9"/>'
            '<text x="53" y="94.5" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" letter-spacing="0.6">ELM RIVER BASIN</text>')
    # bookshelf (left) with geography books and box files
    shelf = '<rect x="6" y="114" width="116" height="124" rx="3" fill="#7A5A3E"/><rect x="12" y="120" width="104" height="114" fill="#4A3628"/>'
    cols = ("#2F6B78", "#C8643E", "#E3B04B", "#5B6FB8", "#4E8B5A", "#9C3D4E", "#D9D2C2", "#3A4656")
    for row, y in enumerate((120, 158, 196)):
        x = 14
        for i in range(9):
            w = 9 + (i * 7 + row * 3) % 6; hgt = 26 + (i * 5 + row) % 8
            if x + w > 114: break
            col = cols[(i + row * 3) % len(cols)]
            if row == 1 and i in (0, 1):
                continue
            shelf += f'<rect x="{x}" y="{y + 34 - hgt}" width="{w}" height="{hgt}" fill="{col}"/><rect x="{x+2}" y="{y + 40 - hgt}" width="{w-4}" height="2" fill="#FFFFFF" opacity="0.35"/>'
            x += w + 1
        shelf += f'<rect x="12" y="{y+34}" width="104" height="4" fill="#7A5A3E"/>'
    # two box files on the middle shelf, labelled
    shelf += ('<rect x="14" y="160" width="22" height="32" fill="#2B3440"/><rect x="17" y="164" width="16" height="14" fill="#FFFFFF"/>'
              '<text x="25" y="170" font-family="Inter" font-weight="800" font-size="3.6" fill="#2B3440" text-anchor="middle">GEO</text>'
              '<text x="25" y="175" font-family="Inter" font-weight="800" font-size="3.6" fill="#2B3440" text-anchor="middle">2041</text>'
              '<rect x="38" y="160" width="22" height="32" fill="#2F6B78"/><rect x="41" y="164" width="16" height="14" fill="#FFFFFF"/>'
              '<text x="49" y="170" font-family="Inter" font-weight="800" font-size="3.6" fill="#2B3440" text-anchor="middle">ETHICS</text>'
              '<text x="49" y="175" font-family="Inter" font-weight="800" font-size="3.6" fill="#2B3440" text-anchor="middle">FORMS</text>')
    # university sign above the head, high and small
    sign = (f'<rect x="164" y="22" width="112" height="26" rx="5" fill="{a}"/>'
            '<path d="M178 40 Q184 30 190 40 Q184 36 178 40 Z M184 40 L184 44" stroke="#F4EFE2" stroke-width="1.6" fill="#F4EFE2"/>'
            '<text x="230" y="33" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.1">UNIVERSITY OF</text>'
            '<text x="230" y="43" font-family="Inter" font-weight="800" font-size="8" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.6">ELMSTEAD</text>'
            '<text x="220" y="58" font-family="Inter" font-weight="700" font-size="5.6" fill="#3E4650" text-anchor="middle" letter-spacing="1.4">GEOGRAPHY · ROOM 2.14</text>')
    # window onto a brick campus quad (top right)
    win = ('<rect x="318" y="20" width="116" height="104" rx="3" fill="#F4EFE2"/>'
           '<defs><clipPath id="lwin"><rect x="324" y="26" width="104" height="92"/></clipPath></defs>'
           '<g clip-path="url(#lwin)"><rect x="324" y="26" width="104" height="92" fill="#BFD9EA"/>'
           '<rect x="330" y="52" width="92" height="52" fill="#A8553A"/>'
           + ''.join(f'<path d="M330 {y} L422 {y}" stroke="#8E4630" stroke-width="0.8"/>' for y in range(56, 104, 5))
           + ''.join(f'<rect x="{x}" y="{y}" width="9" height="12" fill="#F4EFE2"/><rect x="{x+1}" y="{y+1}" width="7" height="10" fill="#6F8FA6"/>' for x in (336, 352, 368, 384, 400) for y in (60, 80))
           + '<path d="M326 46 L426 46 L422 52 L330 52 Z" fill="#7A3A28"/><rect x="371" y="38" width="10" height="10" fill="#F4EFE2"/><circle cx="376" cy="43" r="3" fill="#2B3440"/>'
           '<rect x="324" y="104" width="104" height="14" fill="#7FB27A"/><path d="M324 110 L428 110" stroke="#D9CBA8" stroke-width="3"/>'
           '<rect x="408" y="78" width="4" height="30" fill="#6B4A32"/><circle cx="410" cy="74" r="14" fill="#4E8B5A"/><circle cx="402" cy="82" r="9" fill="#5E9C64"/></g>'
           '<path d="M376 20 L376 124 M318 72 L434 72" stroke="#F4EFE2" stroke-width="5"/>'
           '<rect x="314" y="122" width="124" height="7" rx="2" fill="#E2D8C4"/>')
    # cork board with the term timetable (right, under the window)
    cork = ('<rect x="326" y="136" width="108" height="128" rx="3" fill="#8A6A4A"/><rect x="331" y="141" width="98" height="118" fill="#D2AE7E"/>'
            '<rect x="336" y="146" width="88" height="70" fill="#FFFFFF"/>'
            f'<rect x="336" y="146" width="88" height="12" fill="{o}"/>'
            '<text x="380" y="154.5" font-family="Inter" font-weight="800" font-size="5.6" fill="#2B3440" text-anchor="middle" letter-spacing="0.8">TERM · WEEKS 0-12</text>')
    labels = {0: "GUIDE", 1: "LEC 1", 2: "READ", 4: "SEM", 6: "ESSAY", 9: "MARK", 11: "ADMIN"}
    for wk in range(13):
        col_i, row_i = wk % 4, wk // 4
        x = 340 + col_i * 21; y = 162 + row_i * 13
        fill = "#F6E7B8" if wk in labels else "#EEF1F4"
        cork += (f'<rect x="{x}" y="{y}" width="19" height="11" rx="1.5" fill="{fill}"/>'
                 f'<text x="{x+2}" y="{y+5}" font-family="Inter" font-weight="800" font-size="3.6" fill="#5A6472">W{wk}</text>')
        if wk in labels:
            cork += f'<text x="{x+9.5}" y="{y+9.6}" font-family="Inter" font-weight="800" font-size="3.4" fill="#2B3440" text-anchor="middle">{labels[wk]}</text>'
        if wk in (0, 1, 2):
            cork += f'<path d="M{x+13} {y+3.5} L{x+15} {y+5.5} L{x+18} {y+1.5}" stroke="#3E8E6E" stroke-width="1.2" fill="none" stroke-linecap="round"/>'
    cork += ('<circle cx="380" cy="148" r="2" fill="#C8643E"/>'
             '<g transform="rotate(-4 356 238)"><rect x="336" y="222" width="42" height="32" fill="#FFF3B0"/>'
             '<text x="357" y="234" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle">AI POLICY?</text>'
             '<text x="357" y="243" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle">READ IT</text></g>'
             '<g transform="rotate(4 404 238)"><rect x="384" y="222" width="42" height="32" fill="#F8D0C8"/>'
             '<text x="405" y="234" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle">THE MARK</text>'
             '<text x="405" y="243" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">IS MINE</text></g>'
             f'<circle cx="356" cy="224" r="2" fill="{a}"/><circle cx="405" cy="224" r="2" fill="{a}"/>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#B99B78"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#9A7E5E"/>')
    # stack of essays with a red pen (left of the desk)
    essays = ''.join(f'<rect x="{18 + (i % 2) * 3}" y="{270 - i*4}" width="86" height="6" rx="1" fill="{"#FFFFFF" if i % 2 else "#F1EEE6"}" stroke="#C9C2B4" stroke-width="0.6"/>' for i in range(6))
    essays += ('<rect x="24" y="242" width="78" height="8" rx="1" fill="#FFFFFF" stroke="#C9C2B4" stroke-width="0.6"/>'
               '<text x="63" y="248" font-family="Inter" font-weight="800" font-size="4.4" fill="#5A6472" text-anchor="middle" letter-spacing="0.6">ESSAYS · WEEK 9</text>'
               '<g transform="rotate(-14 64 238)"><rect x="34" y="235" width="58" height="5" rx="2.5" fill="#C0392B"/><path d="M92 235 L100 237.5 L92 240 Z" fill="#E8D8C0"/><rect x="34" y="235" width="10" height="5" rx="2" fill="#2B3440"/></g>')
    # pot plant and mug (right of the desk)
    right = ('<g transform="translate(-70 -160) translate(408 284) scale(0.55) translate(-408 -284)"><path d="M392 284 L388 252 L428 252 L424 284 Z" fill="#C8643E"/><rect x="386" y="248" width="44" height="7" rx="2" fill="#D97C50"/>'
             '<path d="M408 248 C398 226 384 220 374 222 C386 230 396 238 404 248 Z M408 248 C410 222 420 208 432 204 C426 220 418 234 412 248 Z M408 248 C406 230 400 214 392 206 C404 212 410 228 410 246 Z" fill="#4E8B5A"/>'
             '<path d="M408 248 C420 232 434 228 440 230 C430 238 420 244 410 250 Z" fill="#5E9C64"/></g>'
             f'<rect x="396" y="258" width="24" height="26" rx="4" fill="{a}"/><path d="M420 264 Q431 266 429 273 Q427 280 420 278" stroke="{a}" stroke-width="4" fill="none"/>'
             '<path d="M400 268 Q404 264 408 268 Q412 272 416 268" stroke="#F4EFE2" stroke-width="1.6" fill="none"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{rmap}{shelf}{sign}{win}{cork}{desk}{essays}{right}"""


def _cardigan_blouse_lanyard(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; bl = c["blouse"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    knit = ''.join(f'<path d="M{x} 470 L{x} 640" stroke="{sh}" stroke-width="2" opacity="0.5" stroke-dasharray="5 3"/>' for x in (70, 96, 122, 318, 344, 370))
    return f"""
    <defs><clipPath id="cbT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#cbT)">{knit}
      <path d="M174 446 Q220 470 266 446 L252 640 L188 640 Z" fill="{bl}"/>
      <path d="M174 446 L150 640 L172 640 L188 470 Z M266 446 L290 640 L268 640 L252 470 Z" fill="{sh}"/>
      <path d="M34 616 L406 616" stroke="{sh}" stroke-width="12"/>
    </g>
    <path d="M200 452 L220 488 L240 452 Z" fill="{c["skin_shade"]}"/>
    <path d="M206 452 L220 478 L234 452" fill="{c["skin"]}" opacity="0.6"/>
    <path d="M190 446 L212 494 L200 500 L180 456 Z M250 446 L228 494 L240 500 L260 456 Z" fill="{bl}" stroke="#1F3D30" stroke-width="1.2"/>
    {''.join(f'<circle cx="{164 - (y-500)*0.11:.0f}" cy="{y}" r="4" fill="#6B4A32"/><circle cx="{164 - (y-500)*0.11:.0f}" cy="{y}" r="1.3" fill="{sh}"/>' for y in (520, 560, 600))}
    <path d="M198 452 C196 490 206 530 214 556 M242 452 C244 490 234 530 226 556" stroke="{a}" stroke-width="5" fill="none" stroke-linecap="round"/>
    <rect x="214" y="552" width="12" height="8" rx="2" fill="#9AA6B2"/>
    <rect x="196" y="558" width="48" height="58" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="196" y="558" width="48" height="12" rx="4" fill="{a}"/>
    <text x="220" y="566.5" font-family="Inter" font-weight="800" font-size="5.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">ELMSTEAD</text>
    <circle cx="220" cy="584" r="8" fill="{c["skin"]}"/><path d="M212 584 Q212 574 220 574 Q228 574 228 584 L228 590 L212 590 Z" fill="{c["hair"]}" opacity="0.9"/>
    <text x="220" y="602" font-family="Inter" font-weight="800" font-size="6" fill="#2B3440" text-anchor="middle">ROSA</text>
    <text x="220" y="610" font-family="Inter" font-weight="700" font-size="4.4" fill="#5A6472" text-anchor="middle" letter-spacing="0.4">GEOGRAPHY</text>
    <g transform="translate(296 520)"><circle r="11" fill="#F4EFE2"/><path d="M-7 -2 C-3 -6 0 2 4 -2 C6 -4 7 -3 8 -2 M-7 4 C-3 0 0 8 4 4 C6 2 7 3 8 4" stroke="#3E86B8" stroke-width="2" fill="none" stroke-linecap="round"/></g>"""


def _shoulder_flip(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]
    # deep side part on the viewer's left; shoulder-length with ends flipping outward
    top = (f'<path d="M124 300 C110 196 164 140 226 140 C292 140 336 196 318 304 C312 266 300 236 280 216 C254 206 226 196 200 176 C182 206 156 226 138 256 C130 272 126 286 124 300 Z" fill="{h}"/>'
           f'<path d="M200 176 C226 200 260 210 290 220" stroke="{hd}" stroke-width="2.5" fill="none" opacity="0.5"/>'
           f'<path d="M166 168 C192 150 236 146 272 160" stroke="{hl}" stroke-width="6" fill="none" opacity="0.5" stroke-linecap="round"/>'
           f'<path d="M150 200 C164 182 182 172 198 170" stroke="{hl}" stroke-width="3" fill="none" opacity="0.5" stroke-linecap="round"/>')
    left = (f'<path d="M140 236 C118 276 112 334 118 384 C120 404 110 416 96 422 C118 432 144 424 154 406 C146 368 144 318 152 268 Z" fill="{h}"/>'
            f'<path d="M128 300 C124 340 126 376 132 400" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>')
    right = (f'<path d="M298 220 C326 262 330 330 324 386 C322 406 332 418 348 422 C326 432 298 424 288 406 C296 368 300 318 290 262 Z" fill="{h}"/>'
             f'<path d="M314 290 C318 330 316 370 310 398" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>')
    return top + left + right


def _shoulder_flip_back(c):
    hd = c["hair_dark"]
    return (f'<path d="M122 270 C108 330 110 384 120 414 C136 420 150 414 156 404 C148 360 146 320 150 270 Z" fill="{hd}"/>'
            f'<path d="M318 270 C332 330 330 384 320 414 C304 420 290 414 284 404 C292 360 294 320 290 270 Z" fill="{hd}"/>')


def _physio_clinic(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.22"/>'
    # peg rail with resistance-band loops (top left)
    bands = '<rect x="10" y="26" width="108" height="8" rx="3" fill="#8A6A4A"/>'
    for i, col in enumerate(("#E3B04B", "#E2725B", "#3E86B8", "#4E8B5A")):
        x = 22 + i * 26
        bands += (f'<circle cx="{x}" cy="30" r="3" fill="#6B4A32"/>'
                  f'<path d="M{x-6} 32 C{x-12} 64 {x-8} 92 {x} 98 C{x+8} 92 {x+12} 64 {x+6} 32" stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # shelf with foam rollers and a spine model (left)
    shelf = ('<rect x="6" y="114" width="116" height="124" rx="3" fill="#E9E4DA"/><rect x="12" y="120" width="104" height="114" fill="#D6CFC1"/>'
             '<rect x="12" y="176" width="104" height="4" fill="#B9B0A0"/>')
    for i, col in enumerate(("#2F6B78", "#E2725B", "#5B6FB8")):
        y = 150 - i * 14
        shelf += (f'<rect x="16" y="{y}" width="56" height="14" rx="7" fill="{col}"/>'
                  f'<ellipse cx="72" cy="{y+7}" rx="4" ry="7" fill="#FFFFFF" opacity="0.35"/>')
    # spine model on a stand
    shelf += '<rect x="90" y="170" width="16" height="6" rx="2" fill="#6B6B6B"/><rect x="96.5" y="124" width="3" height="48" fill="#8A8A8A"/>'
    shelf += ''.join(f'<rect x="{92 + (0 if i < 3 else 1)}" y="{126 + i*6.3:.1f}" width="{11 - (0 if i < 3 else 1)}" height="5" rx="2" fill="#F1EADB" stroke="#B9AE98" stroke-width="0.6"/>' for i in range(7))
    # folded towels and a box of exercise sheets on the lower shelf
    shelf += ''.join(f'<rect x="16" y="{220 - i*8}" width="44" height="8" rx="3" fill="{col}"/>' for i, col in enumerate(("#FFFFFF", "#CFE3DE", "#FFFFFF", "#CFE3DE")))
    shelf += ('<rect x="66" y="196" width="46" height="32" fill="#FFFFFF" stroke="#B9AE98" stroke-width="0.8"/>'
              f'<rect x="66" y="196" width="46" height="9" fill="{o}"/>'
              '<text x="89" y="202.5" font-family="Inter" font-weight="800" font-size="4.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.4">LEAFLETS</text>'
              '<text x="89" y="214" font-family="Inter" font-weight="700" font-size="3.8" fill="#2B3440" text-anchor="middle">PLAIN</text>'
              '<text x="89" y="221" font-family="Inter" font-weight="700" font-size="3.8" fill="#2B3440" text-anchor="middle">ENGLISH</text>')
    # clinic sign above the head, high and small
    fern = ''.join(f'<path d="M0 0 L{dx} {dy}" stroke="#F4F1EA" stroke-width="1.4" stroke-linecap="round"/>' for dx, dy in ((-4, -3), (4, -3), (-4, -7), (4, -7), (-3, -11), (3, -11)))
    sign = (f'<rect x="160" y="20" width="120" height="28" rx="5" fill="{o}"/>'
            f'<g transform="translate(176 42)"><path d="M0 0 L0 -15" stroke="#F4F1EA" stroke-width="1.6"/>{fern}</g>'
            '<text x="230" y="31" font-family="Inter" font-weight="800" font-size="5.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">BRACKENFORD</text>'
            '<text x="230" y="42" font-family="Inter" font-weight="800" font-size="7.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.6">PHYSIO</text>'
            '<text x="220" y="58" font-family="Inter" font-weight="700" font-size="5.4" fill="#3E4650" text-anchor="middle" letter-spacing="1.4">TREATMENT ROOM 2</text>')
    # window onto a street with trees (top right)
    win = ('<rect x="318" y="20" width="116" height="104" rx="3" fill="#F4F1EA"/>'
           '<defs><clipPath id="pwin"><rect x="324" y="26" width="104" height="92"/></clipPath></defs>'
           '<g clip-path="url(#pwin)"><rect x="324" y="26" width="104" height="92" fill="#C6DFEC"/>'
           '<rect x="324" y="58" width="44" height="50" fill="#D9C7A6"/><rect x="372" y="48" width="56" height="60" fill="#B98A6A"/>'
           + ''.join(f'<rect x="{x}" y="{y}" width="8" height="10" fill="#6F8FA6"/>' for x in (330, 344, 356) for y in (66, 84))
           + ''.join(f'<rect x="{x}" y="{y}" width="9" height="11" fill="#F4F1EA"/><rect x="{x+1}" y="{y+1}" width="7" height="9" fill="#6F8FA6"/>' for x in (380, 396, 412) for y in (56, 76))
           + '<rect x="324" y="104" width="104" height="14" fill="#9AA3AC"/><path d="M324 110 L428 110" stroke="#F4F1EA" stroke-width="1.5" stroke-dasharray="6 5"/>'
           '<rect x="342" y="80" width="4" height="28" fill="#6B4A32"/><circle cx="344" cy="76" r="13" fill="#4E8B5A"/>'
           '<rect x="410" y="84" width="4" height="24" fill="#6B4A32"/><circle cx="412" cy="80" r="11" fill="#5E9C64"/></g>'
           '<path d="M376 20 L376 124 M318 72 L434 72" stroke="#F4F1EA" stroke-width="5"/>'
           '<rect x="314" y="122" width="124" height="7" rx="2" fill="#E2D8C4"/>')
    # whiteboard: the in-service session with seven questions, three ticked
    board = ('<rect x="326" y="136" width="108" height="128" rx="3" fill="#A9B2BC"/><rect x="330" y="140" width="100" height="120" fill="#FFFFFF"/>'
             f'<rect x="330" y="140" width="100" height="13" fill="{a}"/>'
             '<text x="380" y="149" font-family="Inter" font-weight="800" font-size="5.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">IN-SERVICE · WED 1PM</text>'
             '<text x="380" y="162" font-family="Inter" font-weight="800" font-size="5" fill="#2B3440" text-anchor="middle" letter-spacing="0.4">AI: YOUR QUESTIONS</text>')
    qs = ("WHERE TO START?", "EXERCISE SHEETS", "LEAFLETS", "LETTERS", "FRONT DESK", "CPD", "LIMITS")
    for i, q in enumerate(qs):
        y = 172 + i * 8
        board += f'<text x="336" y="{y}" font-family="Inter" font-weight="700" font-size="4.2" fill="#3E4650">{i+1}. {q}</text>'
        if i < 3:
            board += f'<path d="M414 {y-3} L416 {y-1} L420 {y-5}" stroke="#3E8E6E" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    board += ('<rect x="334" y="230" width="18" height="2" fill="#2B3440" opacity="0"/>'
              '<rect x="418" y="254" width="12" height="4" rx="1" fill="#3E86B8"/><rect x="404" y="254" width="12" height="4" rx="1" fill="#E2725B"/>')
    # two sticky notes (left of the window/board, clear of the head)
    notes = ('<g transform="rotate(-5 140 92)"><rect x="124" y="74" width="34" height="30" fill="#FFF3B0"/>'
             '<text x="141" y="86" font-family="Inter" font-weight="800" font-size="4.2" fill="#2B3440" text-anchor="middle">AI FORMATS</text>'
             '<text x="141" y="95" font-family="Inter" font-weight="800" font-size="4.2" fill="#B5462E" text-anchor="middle">I DECIDE</text></g>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#C9B596"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#A8926E"/>')
    # home-exercise sheet with stick figures (left of the desk)
    sheet = ('<g transform="rotate(-3 62 256)"><rect x="20" y="230" width="84" height="48" fill="#FFFFFF" stroke="#C9C2B4" stroke-width="0.7"/>'
             f'<rect x="20" y="230" width="84" height="9" fill="{o}"/>'
             '<text x="62" y="236.6" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">HOME EXERCISES</text>')
    for i in range(3):
        x = 32 + i * 26
        sheet += (f'<circle cx="{x}" cy="247" r="2.4" fill="#2B3440"/><path d="M{x} 249.5 L{x} 258 M{x-5} 252 L{x+5} 252 M{x} 258 L{x-4} 265 M{x} 258 L{x+4} 265" stroke="#2B3440" stroke-width="1.3" stroke-linecap="round"/>'
                  f'<rect x="{x-8}" y="268" width="16" height="2" fill="#9AA6B2"/>')
    sheet += '<text x="62" y="275.5" font-family="Inter" font-weight="700" font-size="3.6" fill="#B5462E" text-anchor="middle">CHECK EVERY LINE</text></g>'
    # rolled band and mug (right of the desk)
    right = (f'<ellipse cx="356" cy="276" rx="16" ry="6" fill="none" stroke="#E3B04B" stroke-width="4"/>'
             f'<rect x="396" y="252" width="24" height="28" rx="4" fill="{a}"/><path d="M420 258 Q431 260 429 267 Q427 274 420 272" stroke="{a}" stroke-width="4" fill="none"/>'
             '<g transform="translate(408 274)"><path d="M0 0 L0 -14" stroke="#F4F1EA" stroke-width="1.5"/>'
             + ''.join(f'<path d="M0 {-3-i*3.5} L{s*4} {-6-i*3.5}" stroke="#F4F1EA" stroke-width="1.3" stroke-linecap="round"/>' for i in range(3) for s in (-1, 1)) + '</g>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{bands}{shelf}{sign}{win}{board}{notes}{desk}{sheet}{right}"""


def _physio_polo(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; pp = c["piping"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="ppT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#ppT)">
      <path d="M34 560 C60 520 80 500 110 488 L104 640 L34 640 Z M406 560 C380 520 360 500 330 488 L336 640 L406 640 Z" fill="{sh}" opacity="0.55"/>
      <path d="M92 500 C88 560 90 600 96 640 M348 500 C352 560 350 600 344 640" stroke="{sh}" stroke-width="3" fill="none"/>
    </g>
    <path d="M196 450 L220 486 L244 450 Z" fill="{c["skin_shade"]}"/>
    <path d="M204 452 L220 476 L236 452" fill="{c["skin"]}" opacity="0.6"/>
    <rect x="210" y="476" width="20" height="62" rx="2" fill="{sh}"/>
    <path d="M220 478 L220 538" stroke="{pp}" stroke-width="1.2" opacity="0.6"/>
    <circle cx="220" cy="494" r="3.4" fill="{pp}"/><circle cx="220" cy="518" r="3.4" fill="{pp}"/>
    <path d="M176 444 Q194 452 212 480 L184 500 Q172 474 166 452 Z" fill="{sh}"/>
    <path d="M264 444 Q246 452 228 480 L256 500 Q268 474 274 452 Z" fill="{sh}"/>
    <path d="M184 500 Q172 474 166 452 M256 500 Q268 474 274 452" stroke="{pp}" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="M187 496 L210 481 M253 496 L230 481" stroke="{a}" stroke-width="2.4" stroke-linecap="round"/>
    <g transform="translate(300 520)"><path d="M0 10 L0 -14" stroke="{pp}" stroke-width="2"/>
      {''.join(f'<path d="M0 {6-i*5} L{s*7} {1-i*5}" stroke="{pp}" stroke-width="2" stroke-linecap="round"/>' for i in range(4) for s in (-1, 1))}
      <text x="0" y="24" font-family="Inter" font-weight="800" font-size="6.4" fill="{pp}" text-anchor="middle" letter-spacing="0.8">BRACKENFORD</text>
      <text x="0" y="32" font-family="Inter" font-weight="700" font-size="5" fill="{pp}" text-anchor="middle" letter-spacing="1.6">PHYSIO</text></g>
    <rect x="116" y="508" width="62" height="30" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="116" y="508" width="62" height="9" rx="4" fill="{a}"/>
    <text x="147" y="528" font-family="Inter" font-weight="800" font-size="8" fill="#2B3440" text-anchor="middle">MATEO</text>
    <text x="147" y="535" font-family="Inter" font-weight="700" font-size="4.4" fill="#5A6472" text-anchor="middle" letter-spacing="0.4">PHYSIOTHERAPIST</text>"""


def _curly_crop(c):
    h = c["hair"]; hl = c["hair_light"]
    # short dark curls on top, tapered (faded) sides with neat sideburns
    base = (f'<path d="M130 282 C120 220 146 166 190 150 C214 140 240 140 262 150 C302 166 322 214 312 282 '
            f'C308 256 300 238 290 228 C270 214 246 208 220 208 C194 208 170 214 152 228 C142 238 134 256 130 282 Z" fill="{h}"/>')
    fade = (f'<path d="M130 282 C126 262 128 244 136 230 L142 240 C140 256 140 270 140 292 C134 292 131 288 130 282 Z" fill="{h}" opacity="0.55"/>'
            f'<path d="M312 282 C316 262 314 244 306 230 L300 240 C302 256 302 270 302 292 C308 292 311 288 312 282 Z" fill="{h}" opacity="0.55"/>')
    curls = ''
    pts = [(150, 198), (162, 176), (180, 160), (200, 150), (222, 146), (244, 150), (264, 160), (282, 176), (294, 198),
           (172, 196), (194, 182), (216, 176), (238, 178), (260, 188), (156, 214), (284, 214), (206, 200), (230, 200)]
    for i, (x, y) in enumerate(pts):
        r = 15 if i < 9 else 12
        curls += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{h}"/>'
    for i, (x, y) in enumerate(pts):
        curls += f'<path d="M{x-6} {y+1} Q{x-4} {y-7} {x+3} {y-6} Q{x+8} {y-3} {x+5} {y+3}" stroke="{hl}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity="0.85"/>'
    return base + fade + curls


def _old_town_square(c):
    a = c["accent"]; o = c["outfit"]
    # gabled houses across the square, lit windows, string lights
    cols = ("#E8C9A0", "#C9DCCF", "#E9B8A8", "#D9D2E6", "#F2DDA6", "#BFD3E2", "#E6C3B0")
    houses = ''
    xs = [96, 150, 204, 258, 312, 366, 420]
    for i, x in enumerate(xs):
        w = 56; top = 96 + (i * 23) % 40; col = cols[i]
        houses += (f'<path d="M{x-2} 440 L{x-2} {top+34} L{x+w/2-2} {top} L{x+w-2} {top+34} L{x+w-2} 440 Z" fill="{col}" stroke="#8A7A6A" stroke-width="1"/>'
                   f'<path d="M{x-6} {top+36} L{x+w/2-2} {top-4} L{x+w+2} {top+36}" stroke="#6B5446" stroke-width="5" fill="none" stroke-linejoin="round"/>')
        for r in range(4):
            for k in range(2):
                wx = x + 8 + k * 24; wy = top + 44 + r * 46
                if wy > 400: continue
                lit = (i + r + k) % 3 == 0
                houses += f'<rect x="{wx}" y="{wy}" width="14" height="20" rx="1" fill="{"#F7D87A" if lit else "#7E93A6"}" stroke="#FFFFFF" stroke-width="1.4"/>'
    # clock tower (left)
    tower = ('<rect x="24" y="64" width="64" height="380" fill="#C7B39A" stroke="#8A7A6A" stroke-width="1"/>'
             '<path d="M18 66 L56 6 L94 66 Z" fill="#4E6B7A"/><rect x="18" y="62" width="76" height="8" fill="#8A7A6A"/>'
             '<circle cx="56" cy="104" r="22" fill="#F4F1EA" stroke="#5A4A3E" stroke-width="3"/>'
             + ''.join(f'<path d="M{56+17*math.cos(math.radians(t)):.1f} {104+17*math.sin(math.radians(t)):.1f} L{56+20*math.cos(math.radians(t)):.1f} {104+20*math.sin(math.radians(t)):.1f}" stroke="#5A4A3E" stroke-width="1.6"/>' for t in range(0, 360, 30))
             + '<path d="M56 104 L56 90 M56 104 L66 108" stroke="#2B3440" stroke-width="2.4" stroke-linecap="round"/>'
             '<rect x="40" y="140" width="32" height="44" rx="16" fill="#5A6F82"/><rect x="40" y="210" width="32" height="44" rx="16" fill="#5A6F82"/>')
    # string lights across the top
    lights = '<path d="M-10 40 Q110 66 220 46 Q330 26 450 52" stroke="#3E3A36" stroke-width="1.2" fill="none"/>'
    for i in range(14):
        t = i / 13; x = -10 + 460 * t
        y = (40 + 26 * 4 * t * (0.5 - t) * 2) if t < 0.5 else (46 + 6 * (t - 0.5) * 2)
        y = 40 + 18 * math.sin(math.pi * t * 2) + 6 * t
        lights += f'<circle cx="{x:.0f}" cy="{y+4:.0f}" r="3.2" fill="{("#F7D87A", "#F29A6E", "#9CD3E0")[i % 3]}"/>'
    # cobbles
    ground = '<rect x="-10" y="436" width="460" height="210" fill="#A89C8E"/>'
    ground += ''.join(f'<ellipse cx="{x + (r % 2) * 14}" cy="{450 + r * 16}" rx="12" ry="6" fill="#968A7C"/>' for r in range(12) for x in range(-6, 450, 28))
    # route board on a post (left)
    board = ('<rect x="56" y="300" width="6" height="140" fill="#3E4650"/>'
             '<rect x="6" y="200" width="110" height="112" rx="4" fill="#F4F1EA" stroke="#3E4650" stroke-width="2"/>'
             f'<rect x="6" y="200" width="110" height="16" rx="4" fill="{o}"/>'
             '<text x="61" y="211" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">TODAY\'S ROUTE</text>')
    stops = ("MEET", "TOWER", "BRIDGE", "MARKET", "STEPS", "CAFE", "END")
    board += '<path d="M20 226 L20 300" stroke="#9AA6B2" stroke-width="1.5" stroke-dasharray="3 3"/>'
    for i, s in enumerate(stops):
        y = 228 + i * 11.6
        done = i < 3
        board += (f'<circle cx="20" cy="{y:.1f}" r="4.6" fill="{a if done else "#FFFFFF"}" stroke="{a}" stroke-width="1.4"/>'
                  f'<text x="20" y="{y+2:.1f}" font-family="Inter" font-weight="800" font-size="5" fill="{"#FFFFFF" if done else a}" text-anchor="middle">{i+1}</text>'
                  f'<text x="30" y="{y+2.2:.1f}" font-family="Inter" font-weight="700" font-size="6" fill="#2B3440">{s}</text>')
        if done:
            board += f'<path d="M94 {y-1:.1f} L97 {y+2:.1f} L103 {y-4:.1f}" stroke="#3E8E6E" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    # meet-here A-frame sign (right)
    sign = ('<path d="M338 440 L352 300 M428 440 L414 300" stroke="#5A4A3E" stroke-width="5"/>'
            '<rect x="332" y="296" width="102" height="118" rx="5" fill="#2E3B38" stroke="#5A4A3E" stroke-width="4"/>'
            f'<rect x="338" y="302" width="90" height="16" rx="3" fill="{o}"/>'
            '<text x="383" y="312.5" font-family="Inter" font-weight="800" font-size="6.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.5">CORROWBY</text>'
            '<text x="383" y="330" font-family="Inter" font-weight="800" font-size="7" fill="#F4F1EA" text-anchor="middle" letter-spacing="1">STORY WALKS</text>'
            '<text x="383" y="352" font-family="Inter" font-weight="800" font-size="12" fill="#F7D87A" text-anchor="middle">MEET HERE</text>'
            '<text x="383" y="368" font-family="Inter" font-weight="700" font-size="6.4" fill="#F4F1EA" text-anchor="middle">2 PM · OLD TOWN</text>'
            '<text x="383" y="378" font-family="Inter" font-weight="700" font-size="6.4" fill="#F4F1EA" text-anchor="middle">&amp; HARBOUR</text>')
    # two notes pinned on the sign
    sign += ('<g transform="rotate(-4 356 398)"><rect x="338" y="386" width="40" height="22" fill="#FFF3B0"/>'
             '<text x="358" y="395" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle">CHECK EVERY</text>'
             '<text x="358" y="403" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">DATE</text></g>'
             '<g transform="rotate(5 408 398)"><rect x="388" y="386" width="42" height="22" fill="#CDEBE4"/>'
             '<text x="409" y="395" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle">LEGEND?</text>'
             '<text x="409" y="403" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">SAY SO</text></g>')
    # closed tour umbrella leaning on the sign
    umb = (f'<path d="M322 440 L330 330" stroke="#2B3440" stroke-width="2.4"/>'
           f'<path d="M330 330 L322 352 Q326 390 323 412 L331 412 Q333 390 336 352 Z" fill="{a}"/>'
           '<path d="M322 440 Q318 446 324 448" stroke="#2B3440" stroke-width="2.4" fill="none"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{houses}{tower}{lights}{ground}{board}{sign}"""


def _guide_raincoat(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="grT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="M146 456 Q220 424 294 456 L284 474 Q220 448 156 474 Z" fill="{sh}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#grT)">
      <path d="M34 560 C60 520 80 500 110 488 L104 640 L34 640 Z M406 560 C380 520 360 500 330 488 L336 640 L406 640 Z" fill="{sh}" opacity="0.5"/>
      <path d="M118 470 C112 540 110 590 114 640 M322 470 C328 540 330 590 326 640" stroke="{sh}" stroke-width="3" fill="none"/>
      <rect x="40" y="586" width="360" height="9" fill="#E9ECEF" opacity="0.75"/>
    </g>
    <path d="M178 444 C176 420 190 408 214 408 L214 486 Q190 480 178 444 Z" fill="{o}" stroke="{sh}" stroke-width="2"/>
    <path d="M262 444 C264 420 250 408 226 408 L226 486 Q250 480 262 444 Z" fill="{o}" stroke="{sh}" stroke-width="2"/>
    <path d="M214 410 L226 410 L226 486 L214 486 Z" fill="{c["skin_shade"]}" opacity="0.0"/>
    <path d="M220 420 L220 640" stroke="#2B2B2B" stroke-width="3"/>
    <path d="M220 420 L220 640" stroke="#BFC5CC" stroke-width="1" stroke-dasharray="2 2"/>
    <rect x="216" y="430" width="8" height="16" rx="2" fill="#BFC5CC"/>
    <rect x="262" y="528" width="58" height="12" rx="3" fill="{sh}"/>
    <path d="M232 468 L238 470 L240 482 L234 484 Z" fill="#1E1E22"/><circle cx="236" cy="466" r="4.2" fill="#2B2B30"/>
    <path d="M236 484 C246 510 256 520 270 530" stroke="#1E1E22" stroke-width="1.5" fill="none"/>
    <path d="M188 480 L162 512 M206 486 L170 512" stroke="{a}" stroke-width="3" stroke-linecap="round"/>
    <rect x="114" y="510" width="72" height="36" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="114" y="510" width="72" height="10" rx="4" fill="{a}"/>
    <text x="150" y="517.6" font-family="Inter" font-weight="800" font-size="4.4" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.2">CORROWBY STORY WALKS</text>
    <text x="150" y="533" font-family="Inter" font-weight="800" font-size="10" fill="#2B3440" text-anchor="middle">NOOR</text>
    <text x="150" y="541.5" font-family="Inter" font-weight="700" font-size="5" fill="#5A6472" text-anchor="middle" letter-spacing="1">TOUR GUIDE</text>"""


def _bobble_hat_waves(c):
    h = c["hair"]; hl = c["hair_light"]; hat = c["hat"]; hd = c["hat_shade"]
    locks = (f'<path d="M124 236 C112 280 114 334 124 380 C134 364 140 330 144 300 C146 278 150 258 156 242 Z" fill="{h}"/>'
             f'<path d="M316 236 C328 280 326 334 316 380 C306 364 300 330 296 300 C294 278 290 258 284 242 Z" fill="{h}"/>'
             f'<path d="M132 260 C124 300 126 336 130 360 M308 260 C316 300 314 336 310 360" stroke="{hl}" stroke-width="2.5" fill="none" opacity="0.7" stroke-linecap="round"/>')
    dome = f'<path d="M120 236 C110 166 158 112 220 110 C282 112 330 166 320 236 Z" fill="{hat}"/>'
    ribs = ''.join(f'<path d="M{220 + k*16} 118 C{220 + k*20} 160 {220 + k*24} 196 {220 + k*26} 222" stroke="{hd}" stroke-width="2.2" fill="none" opacity="0.6"/>' for k in range(-5, 6))
    cuff = (f'<path d="M114 212 Q220 184 326 212 L328 252 Q220 226 112 252 Z" fill="{hd}"/>'
            + ''.join(f'<path d="M{x} {214 - 24*math.sin(math.pi*(x-114)/212)*0.9 + 4:.1f} L{x} {250 - 24*math.sin(math.pi*(x-114)/212):.1f}" stroke="{hat}" stroke-width="3" opacity="0.55"/>' for x in range(122, 324, 10)))
    pom = (f'<circle cx="220" cy="104" r="24" fill="{hat}"/>'
           + ''.join(f'<circle cx="{220 + 20*math.cos(math.radians(t)):.1f}" cy="{104 + 20*math.sin(math.radians(t)):.1f}" r="7" fill="{hat}"/>' for t in range(0, 360, 30))
           + ''.join(f'<path d="M{220 + 10*math.cos(math.radians(t)):.1f} {104 + 10*math.sin(math.radians(t)):.1f} l{6*math.cos(math.radians(t)):.1f} {6*math.sin(math.radians(t)):.1f}" stroke="{hd}" stroke-width="2" stroke-linecap="round" opacity="0.7"/>' for t in range(15, 360, 40)))
    label = f'<rect x="286" y="220" width="18" height="12" rx="2" fill="{c["accent"]}" transform="rotate(10 295 226)"/>'
    ribs = f'<defs><clipPath id="bhD"><path d="M120 236 C110 166 158 112 220 110 C282 112 330 166 320 236 Z"/></clipPath></defs><g clip-path="url(#bhD)">{ribs}</g>'
    return locks + dome + ribs + cuff + pom + label


def _bobble_hat_waves_back(c):
    h = c["hair"]; hl = c["hair_light"]
    side = (f'<path d="M126 250 C100 320 98 400 112 456 Q138 472 162 452 C152 390 150 320 156 262 Z" fill="{h}"/>'
            f'<path d="M118 320 C112 360 116 400 124 440 M138 300 C134 350 136 400 144 446" stroke="{hl}" stroke-width="3" fill="none" opacity="0.6" stroke-linecap="round"/>')
    return side + f'<g transform="matrix(-1 0 0 1 440 0)">{side}</g>'


def _tallow_crest(x, y, k=1.0, flame="#F2B84B", water="#FFFFFF"):
    """Made-up Tallowmere emblem: a candle flame over two wavy lines of a mere."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M0 -14 C5 -8 6 -3 0 2 C-6 -3 -5 -8 0 -14 Z" fill="{flame}"/><path d="M0 -6 C2 -3 2 -1 0 1 C-2 -1 -2 -3 0 -6 Z" fill="#FFFFFF" opacity="0.7"/>'
            f'<rect x="-2.5" y="2" width="5" height="5" fill="{water}"/>'
            f'<path d="M-9 10 Q-4.5 7 0 10 Q4.5 13 9 10 M-9 14 Q-4.5 11 0 14 Q4.5 17 9 14" stroke="{water}" stroke-width="1.5" fill="none" stroke-linecap="round"/></g>')


def _head_office(c):
    a = c["accent"]; o = c["outfit"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.2"/>'
    # framed pupil painting of the school (top left)
    art = ('<rect x="8" y="20" width="112" height="86" rx="3" fill="#2B3440"/><rect x="13" y="25" width="102" height="76" fill="#FFFDF6"/>'
           '<circle cx="98" cy="40" r="9" fill="#F7C548"/>'
           + ''.join(f'<path d="M98 40 L{98 + 15*math.cos(math.radians(t)):.1f} {40 + 15*math.sin(math.radians(t)):.1f}" stroke="#F7C548" stroke-width="1.6" stroke-linecap="round"/>' for t in range(0, 360, 45))
           + '<path d="M22 92 L22 62 L48 44 L74 62 L74 92 Z" fill="#E2725B"/><path d="M18 64 L48 42 L78 64" stroke="#7A3A28" stroke-width="3" fill="none" stroke-linecap="round"/>'
           '<rect x="42" y="74" width="12" height="18" fill="#5B6FB8"/><rect x="28" y="66" width="9" height="9" fill="#BFD9EA"/><rect x="59" y="66" width="9" height="9" fill="#BFD9EA"/>'
           '<path d="M15 94 Q60 88 113 94 L113 99 L15 99 Z" fill="#7FB27A"/>'
           + ''.join(f'<path d="M{x} 92 L{x} 84 M{x-3} 88 L{x+3} 88" stroke="#2B3440" stroke-width="1.2" stroke-linecap="round"/><circle cx="{x}" cy="81.5" r="2.4" fill="#2B3440"/>' for x in (86, 96))
           + '<text x="100" y="72" font-family="Inter" font-weight="800" font-size="5" fill="#C8643E" text-anchor="middle" transform="rotate(-6 100 72)">OUR</text>'
           '<text x="100" y="78" font-family="Inter" font-weight="800" font-size="5" fill="#3E86B8" text-anchor="middle" transform="rotate(-6 100 78)">SCHOOL</text>')
    # shelf of labelled ring binders (left)
    shelf = '<rect x="6" y="114" width="116" height="124" rx="3" fill="#7A5A3E"/><rect x="12" y="120" width="104" height="114" fill="#4A3628"/>'
    shelf += '<rect x="12" y="176" width="104" height="4" fill="#7A5A3E"/>'
    binders = (("POLICIES", "#2F6B78"), ("GOVERNORS", "#8E3B46"), ("SIP", "#D9A43A"), ("TIMETABLE", "#5B6FB8"))
    for i, (lab, col) in enumerate(binders):
        x = 16 + i * 25
        shelf += (f'<rect x="{x}" y="124" width="22" height="52" rx="1.5" fill="{col}"/><rect x="{x+4}" y="130" width="14" height="40" rx="1" fill="#FFFFFF"/>'
                  f'<circle cx="{x+11}" cy="166" r="2.6" fill="{col}"/>'
                  f'<text x="0" y="0" font-family="Inter" font-weight="800" font-size="4.6" fill="#2B3440" text-anchor="middle" letter-spacing="0.3" transform="translate({x+12.6} 148) rotate(-90)">{lab}</text>')
    # lower shelf: a locked grey box (safeguarding stays in its own locked system) and a stack of governor packs
    shelf += ('<rect x="16" y="196" width="50" height="34" rx="2" fill="#6E7781"/><rect x="16" y="196" width="50" height="8" rx="2" fill="#5A626B"/>'
              '<rect x="37" y="208" width="8" height="10" rx="1.5" fill="#D9B45A"/><path d="M38.5 208 L38.5 205 Q41 201 43.5 205 L43.5 208" stroke="#D9B45A" stroke-width="1.6" fill="none"/>'
              '<rect x="20" y="221" width="42" height="7" fill="#FFFFFF"/>'
              '<text x="41" y="226.6" font-family="Inter" font-weight="800" font-size="3.8" fill="#2B3440" text-anchor="middle" letter-spacing="0.2">PEOPLE ONLY</text>')
    shelf += ''.join(f'<rect x="{72 + (i % 2) * 2}" y="{224 - i*6}" width="38" height="6" rx="1" fill="{"#FFFFFF" if i % 2 else "#EDE6D6"}" stroke="#B9AE98" stroke-width="0.5"/>' for i in range(5))
    # school sign above the head, high and small
    sign = (f'<rect x="160" y="20" width="120" height="28" rx="5" fill="{o}"/>'
            + _tallow_crest(176, 34, 0.95, flame=a)
            + '<text x="232" y="31" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.2">TALLOWMERE</text>'
            '<text x="232" y="42" font-family="Inter" font-weight="800" font-size="6.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="1.6">PRIMARY</text>'
            '<text x="220" y="58" font-family="Inter" font-weight="700" font-size="5.4" fill="#3E4650" text-anchor="middle" letter-spacing="1.4">HEADTEACHER · OFFICE</text>')
    # window onto a snowy playground (top right)
    win = ('<rect x="318" y="20" width="116" height="104" rx="3" fill="#F4F1EA"/>'
           '<defs><clipPath id="hwin"><rect x="324" y="26" width="104" height="92"/></clipPath></defs>'
           '<g clip-path="url(#hwin)"><rect x="324" y="26" width="104" height="92" fill="#C9D3DC"/>'
           '<path d="M324 84 Q360 78 428 82 L428 118 L324 118 Z" fill="#F7F9FB"/>'
           '<path d="M324 70 L354 70 L354 84 L324 86 Z" fill="#A8553A"/><path d="M322 70 L340 58 L358 70 Z" fill="#7A3A28"/><path d="M322 70 L340 58 L358 70" stroke="#FFFFFF" stroke-width="2.4" fill="none"/>'
           '<rect x="330" y="74" width="7" height="7" fill="#F2D27A"/><rect x="343" y="74" width="7" height="7" fill="#F2D27A"/>'
           # climbing frame
           '<path d="M372 100 L380 76 L388 100 M396 100 L404 76 L412 100 M380 76 L404 76" stroke="#D8432F" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
           '<path d="M378 82 L406 82 M376 90 L408 90" stroke="#3E86B8" stroke-width="1.8"/><path d="M378 75 L406 75" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"/>'
           # bare tree
           '<path d="M418 100 L418 62 M418 76 L410 66 M418 70 L426 60 M418 84 L426 78" stroke="#5A4A3E" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
           '<path d="M408 65 L412 66 M425 59 L428 60" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>'
           # footprints and snowman
           + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.6" ry="1" fill="#C9D3DC"/>' for x, y in ((340, 112), (346, 108), (352, 112), (358, 108), (364, 112)))
           + '<circle cx="364" cy="102" r="6" fill="#FFFFFF"/><circle cx="364" cy="93" r="4" fill="#FFFFFF"/><path d="M364 93 L368 94" stroke="#F28C28" stroke-width="1.4"/>'
           + ''.join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#FFFFFF"/>' for x, y in ((330, 34), (346, 46), (362, 32), (380, 50), (394, 36), (410, 48), (424, 34), (370, 62), (402, 60), (338, 56), (418, 72)))
           + '</g><path d="M376 20 L376 124 M318 72 L434 72" stroke="#F4F1EA" stroke-width="5"/>'
           '<rect x="314" y="122" width="124" height="7" rx="2" fill="#E2D8C4"/>')
    # whiteboard: this week's papers to sign, three ticked
    board = ('<rect x="326" y="136" width="108" height="128" rx="3" fill="#A9B2BC"/><rect x="330" y="140" width="100" height="120" fill="#FFFFFF"/>'
             f'<rect x="330" y="140" width="100" height="13" fill="{a}"/>'
             '<text x="380" y="149" font-family="Inter" font-weight="800" font-size="5.6" fill="#2B3440" text-anchor="middle" letter-spacing="0.8">PAPERS TO SIGN</text>')
    items = ("AI POLICY", "HOMEWORK", "SNOW-DAY LETTER", "GOVERNORS", "TIMETABLE", "IMPROVEMENT PLAN", "NEVER AI'S DESK")
    for i, q in enumerate(items):
        y = 164 + i * 9
        board += f'<text x="336" y="{y}" font-family="Inter" font-weight="700" font-size="4.4" fill="{"#B5462E" if i == 6 else "#3E4650"}">{i+1}. {q}</text>'
        if i < 3:
            board += f'<path d="M414 {y-3} L416 {y-1} L420 {y-5}" stroke="#3E8E6E" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
    board += ('<g transform="rotate(3 380 235)"><rect x="350" y="224" width="60" height="22" fill="#F8D0C8"/>'
              '<text x="380" y="233" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle">SAFEGUARDING?</text>'
              '<text x="380" y="241" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">TELL THE DSL NOW</text></g>'
              f'<circle cx="380" cy="225" r="1.8" fill="{a}"/>')
    # sticky note between the binders and the sign, clear of the head
    notes = ('<g transform="rotate(-5 141 89)"><rect x="124" y="72" width="36" height="32" fill="#FFF3B0"/>'
             '<text x="142" y="84" font-family="Inter" font-weight="800" font-size="4.4" fill="#2B3440" text-anchor="middle">AI DRAFTS</text>'
             '<text x="142" y="93" font-family="Inter" font-weight="800" font-size="4.2" fill="#B5462E" text-anchor="middle">PEOPLE</text>'
             '<text x="142" y="100" font-family="Inter" font-weight="800" font-size="4.2" fill="#B5462E" text-anchor="middle">DECIDE</text></g>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#8C6A4C"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#6E5238"/>'
            '<path d="M-10 296 L450 296" stroke="#7A5C40" stroke-width="1" opacity="0.6"/>')
    # wire in-tray with papers flagged SIGN HERE, and a fountain pen (left of the desk)
    tray = ('<path d="M16 280 L22 256 L104 256 L110 280 Z" fill="none" stroke="#5A626B" stroke-width="2.2"/>'
            + ''.join(f'<rect x="{26 + (i % 2) * 2}" y="{258 - i*4}" width="76" height="5" rx="1" fill="{"#FFFFFF" if i % 2 else "#F1EEE6"}" stroke="#C9C2B4" stroke-width="0.5"/>' for i in range(4))
            + '<rect x="30" y="236" width="68" height="10" rx="1" fill="#FFFFFF" stroke="#C9C2B4" stroke-width="0.5"/>'
            '<text x="64" y="243" font-family="Inter" font-weight="800" font-size="4.6" fill="#5A6472" text-anchor="middle" letter-spacing="0.8">TO SIGN</text>'
            '<path d="M90 236 L102 236 L102 228 L96 231 L90 228 Z" fill="#D8432F"/>'
            '<path d="M16 280 L110 280" stroke="#5A626B" stroke-width="2.6"/>'
            '<g transform="rotate(-8 140 272)"><rect x="112" y="269" width="44" height="6" rx="3" fill="#1E2A44"/><rect x="146" y="269" width="5" height="6" fill="#D9B45A"/>'
            '<path d="M112 269 L104 272 L112 275 Z" fill="#D9B45A"/></g>')
    # mug and a snow globe (right of the desk)
    right = (f'<rect x="396" y="252" width="24" height="28" rx="4" fill="{a}"/><path d="M420 258 Q431 260 429 267 Q427 274 420 272" stroke="{a}" stroke-width="4" fill="none"/>'
             + _tallow_crest(408, 265, 0.55, flame="#FFFFFF", water="#FFFFFF")
             + '<rect x="349" y="272" width="22" height="8" rx="2" fill="#6E5238"/><circle cx="360" cy="263" r="11" fill="#D8E8F2" opacity="0.9"/>'
             '<path d="M350 267 Q360 264 370 267 L370 271 L350 271 Z" fill="#FFFFFF"/><path d="M360 258 L355 266 L365 266 Z" fill="#4E8B5A"/>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="0.9" fill="#FFFFFF"/>' for x, y in ((354, 259), (366, 258), (360, 254), (364, 262)))
             + '<path d="M353 256 Q356 253 360 254" stroke="#FFFFFF" stroke-width="1.3" fill="none" opacity="0.8"/>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{art}{shelf}{sign}{win}{board}{notes}{desk}{tray}{right}"""


def _suit_knit_tie(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; sht = c["shirt"]; tie = c["tie"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    return f"""
    <defs><clipPath id="skT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#skT)">
      <path d="M172 446 Q220 470 268 446 L256 640 L184 640 Z" fill="{sht}"/>
      <path d="M220 640 L220 640" />
      <path d="M92 500 C88 560 90 600 96 640 M348 500 C352 560 350 600 344 640" stroke="{sh}" stroke-width="3" fill="none"/>
    </g>
    <path d="M196 450 L220 476 L244 450 L238 444 L220 462 L202 444 Z" fill="{sht}" stroke="#B9C6D6" stroke-width="1"/>
    <path d="M211 466 L229 466 L226 480 L214 480 Z" fill="{tie}"/>
    <path d="M214 480 L226 480 L234 600 L220 616 L206 600 Z" fill="{tie}"/>
    {''.join(f'<path d="M{213 - (y-484)*0.06:.1f} {y} L{227 + (y-484)*0.06:.1f} {y}" stroke="#000000" stroke-width="1" opacity="0.18"/>' for y in range(488, 604, 6))}
    <rect x="206" y="540" width="28" height="3.5" rx="1.5" fill="#C9CED6"/>
    <path d="M176 446 L206 540 L186 640 L150 640 L148 560 L136 520 L160 508 L150 484 Z" fill="{o}"/>
    <path d="M264 446 L234 540 L254 640 L290 640 L292 560 L304 520 L280 508 L290 484 Z" fill="{o}"/>
    <path d="M176 446 L150 484 L160 508 L136 520 L196 600 M264 446 L290 484 L280 508 L304 520 L244 600" stroke="{sh}" stroke-width="3" fill="none" stroke-linejoin="round"/>
    <path d="M150 484 L160 508 L136 520 Z M290 484 L280 508 L304 520 Z" fill="{sh}" opacity="0.6"/>
    <circle cx="214" cy="612" r="4" fill="{sh}"/><circle cx="214" cy="636" r="4" fill="{sh}"/>
    <path d="M300 556 L336 556" stroke="{sh}" stroke-width="2.5"/>
    <path d="M304 556 L310 544 L316 552 L322 542 L328 556 Z" fill="{a}"/>
    <g transform="translate(156 530)"><circle r="9" fill="#F4F1EA" stroke="{a}" stroke-width="1.6"/></g>
    {_tallow_crest(156, 531, 0.48, flame=a, water="#2F6B78")}
    <rect x="300" y="580" width="66" height="28" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="300" y="580" width="66" height="8" rx="4" fill="{a}"/>
    <text x="333" y="599" font-family="Inter" font-weight="800" font-size="7" fill="#2B3440" text-anchor="middle">MR ADEYEMI</text>
    <text x="333" y="605.5" font-family="Inter" font-weight="700" font-size="4.2" fill="#5A6472" text-anchor="middle" letter-spacing="0.4">HEADTEACHER</text>"""


def _salt_pepper_crop(c):
    h = c["hair"]; g = c["hair_grey"]
    # close-cropped coily hair, gently receding at the temples, greying through and at the sides
    base = (f'<path d="M132 268 C126 214 150 170 196 156 C212 152 228 152 244 156 C290 170 314 214 308 268 '
            f'C304 250 298 236 288 226 C282 214 274 204 262 200 C246 196 232 200 220 200 C208 200 194 196 178 200 C166 204 158 214 152 226 C142 236 136 250 132 268 Z" fill="{h}"/>')
    sides = (f'<path d="M132 268 C131 280 132 290 134 298 L139 297 C138 286 138 276 140 262 Z" fill="{g}" opacity="0.75"/>'
             f'<path d="M308 268 C309 280 308 290 306 298 L301 297 C302 286 302 276 300 262 Z" fill="{g}" opacity="0.75"/>')
    flecks = ''
    for i in range(70):
        x = 146 + (i * 37) % 150; y = 164 + (i * 23) % 52
        # keep flecks inside the hair shape (above the hairline curve)
        lim = 200 + abs(x - 220) * 0.28 if abs(x - 220) < 60 else 214 + (abs(x - 220) - 60) * 0.5
        if y > lim - 4: continue
        if abs(x - 220) > 76 and y < 190: continue
        col = g if i % 3 else c["hair_light"]
        flecks += f'<circle cx="{x}" cy="{y}" r="{1.6 + (i % 3) * 0.4:.1f}" fill="{col}" opacity="0.85"/>'
    clip = ('<defs><clipPath id="sppC"><path d="M132 268 C126 214 150 170 196 156 C212 152 228 152 244 156 C290 170 314 214 308 268 '
            'C304 250 298 236 288 226 C282 214 274 204 262 200 C246 196 232 200 220 200 C208 200 194 196 178 200 C166 204 158 214 152 226 C142 236 136 250 132 268 Z"/></clipPath></defs>')
    return base + sides + clip + f'<g clip-path="url(#sppC)">{flecks}</g>'


def _quill(x, y, k=1.0, col="#E8774A", ink="#2E3440"):
    """Made-up Quillmoor logo: a feather quill over a small ink dot, centred at x, y."""
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-6 9 C-6 -2 0 -10 9 -12 C6 -4 3 4 -4 9 Z" fill="{col}"/>'
            f'<path d="M-7 11 L5 -7" stroke="{ink}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<circle cx="-8" cy="12" r="1.8" fill="{ink}"/></g>')


def _clock(cx, cy, hh, mm, label, a, night=False):
    face = "#2E3440" if night else "#FFFFFF"; ink = "#F4EEE4" if night else "#2E3440"
    ha = math.radians((hh % 12 + mm / 60) * 30 - 90); ma = math.radians(mm * 6 - 90)
    ticks = ''.join(f'<path d="M{cx + 10.5*math.cos(math.radians(t)):.1f} {cy + 10.5*math.sin(math.radians(t)):.1f} L{cx + 12.5*math.cos(math.radians(t)):.1f} {cy + 12.5*math.sin(math.radians(t)):.1f}" stroke="{ink}" stroke-width="1" />' for t in range(0, 360, 30))
    return (f'<circle cx="{cx}" cy="{cy}" r="15.5" fill="{a}"/><circle cx="{cx}" cy="{cy}" r="13.5" fill="{face}"/>{ticks}'
            f'<path d="M{cx} {cy} L{cx + 6.5*math.cos(ha):.1f} {cy + 6.5*math.sin(ha):.1f}" stroke="{ink}" stroke-width="2" stroke-linecap="round"/>'
            f'<path d="M{cx} {cy} L{cx + 10*math.cos(ma):.1f} {cy + 10*math.sin(ma):.1f}" stroke="{ink}" stroke-width="1.3" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="1.5" fill="{a}"/>'
            f'<text x="{cx}" y="{cy + 25}" font-family="Inter" font-weight="800" font-size="5" fill="#2E3440" text-anchor="middle" letter-spacing="0.8">{label}</text>'
            f'<text x="{cx}" y="{cy + 32}" font-family="Inter" font-weight="700" font-size="4.4" fill="#6A6F7A" text-anchor="middle">{hh:02d}:{mm:02d}</text>')


def _lisbon_home_office(c):
    a = c["accent"]; t = c["tile"]
    glow = '<circle cx="220" cy="250" r="180" fill="#FFFFFF" opacity="0.25"/>'
    # window onto pastel houses and terracotta roofs, river in the distance (top left)
    win = ('<rect x="8" y="16" width="116" height="112" rx="3" fill="#FBF7F0"/>'
           '<defs><clipPath id="lwin"><rect x="14" y="22" width="104" height="100"/></clipPath>'
           '<linearGradient id="lsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFD8EC"/><stop offset="1" stop-color="#F6DCC0"/></linearGradient></defs>'
           '<g clip-path="url(#lwin)"><rect x="14" y="22" width="104" height="100" fill="url(#lsky)"/>'
           '<circle cx="96" cy="40" r="8" fill="#FBE3A6"/>'
           '<rect x="14" y="62" width="104" height="8" fill="#8DB4CF"/><path d="M14 64 L118 64" stroke="#FFFFFF" stroke-width="0.8" opacity="0.7"/>')
    houses = (("#F2C94C", 14, 78, 22), ("#F2A7A0", 36, 72, 20), ("#9CC3D9", 56, 80, 22), ("#F4EEE4", 78, 70, 18), ("#E9B86A", 96, 76, 24))
    for col, x, y, w in houses:
        win += (f'<rect x="{x}" y="{y}" width="{w}" height="{126 - y}" fill="{col}"/>'
                f'<path d="M{x-2} {y} L{x + w/2:.1f} {y - 8} L{x + w + 2} {y} Z" fill="#C8643E"/>')
        for wy in range(y + 7, 120, 12):
            for wx in (x + 4, x + w - 9):
                win += f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="#5A6B80" opacity="0.75"/>'
    win += ('</g><path d="M66 16 L66 128 M8 66 L124 66" stroke="#FBF7F0" stroke-width="5"/>'
            '<rect x="4" y="126" width="124" height="7" rx="2" fill="#D9CDB8"/>')
    # three city clocks above the head
    clocks = (_clock(176, 34, 3, 30, "TORONTO", t, night=True) + _clock(220, 34, 8, 30, "LISBON", a)
              + _clock(264, 34, 16, 30, "MANILA", t))
    # shelf: trailing plant, books, DECISION LOG notebook, Quillmoor box (left, below the window)
    shelf = ('<rect x="6" y="196" width="120" height="6" rx="2" fill="#A97E4A"/>'
             '<rect x="14" y="174" width="24" height="22" rx="3" fill="#C8643E"/><rect x="12" y="172" width="28" height="5" rx="2" fill="#D97C50"/>'
             + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="4" fill="#5E9C6A" transform="rotate({r} {x} {y})"/>' for x, y, r in ((18, 168, -30), (28, 162, 10), (36, 168, 30), (14, 184, -70), (42, 182, 60)))
             + '<path d="M20 172 C12 180 12 186 14 188 M34 172 C42 178 44 186 42 190" stroke="#3E7A4E" stroke-width="1.3" fill="none"/>')
    for i, (col, h) in enumerate((("#2F5FA8", 34), ("#E8774A", 30), ("#5E7FA6", 36), ("#EFE3CC", 28))):
        shelf += f'<rect x="{50 + i*9}" y="{196 - h}" width="8" height="{h}" rx="1" fill="{col}"/>'
    shelf += ('<g transform="rotate(-8 100 180)"><rect x="88" y="164" width="26" height="32" rx="2" fill="#2E3440"/><rect x="108" y="164" width="3" height="32" fill="' + a + '"/>'
              '<text x="0" y="0" font-family="Inter" font-weight="800" font-size="4" fill="#F4EEE4" text-anchor="middle" transform="translate(99 176)">DECISION</text>'
              '<text x="0" y="0" font-family="Inter" font-weight="800" font-size="4" fill="#F4EEE4" text-anchor="middle" transform="translate(99 182)">LOG</text></g>')
    # sticky notes on the wall under the shelf (left)
    notes = ('<g transform="rotate(-6 146 96)"><rect x="128" y="78" width="38" height="36" fill="#FFF3B0"/>'
             '<text x="147" y="90" font-family="Inter" font-weight="800" font-size="4.4" fill="#2E3440" text-anchor="middle">APPROVED</text>'
             '<text x="147" y="98" font-family="Inter" font-weight="800" font-size="4.4" fill="#2E3440" text-anchor="middle">TOOLS</text>'
             '<text x="147" y="106" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">ONLY</text></g>'
             '<g transform="rotate(5 294 96)"><rect x="275" y="78" width="38" height="36" fill="#CFE6F2"/>'
             '<text x="294" y="91" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">I READ IT,</text>'
             '<text x="294" y="99" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">I SEND IT</text>'
             '<path d="M284 105 L304 105" stroke="#2F5FA8" stroke-width="1.4"/></g>')
    # day plan pinned on a cork board (right)
    board = ('<rect x="318" y="18" width="116" height="150" rx="3" fill="#B98C5C"/><rect x="322" y="22" width="108" height="142" fill="#D8B184"/>'
             '<rect x="328" y="28" width="96" height="130" fill="#FFFFFF"/>'
             f'<rect x="328" y="28" width="96" height="14" fill="{t}"/>'
             '<text x="376" y="38" font-family="Inter" font-weight="800" font-size="5.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">TODAY · JUN</text>'
             f'<circle cx="376" cy="25" r="2.2" fill="{a}"/>')
    plan = (("08:30", "CATCH-UP"), ("09:15", "UPDATE"), ("10:00", "FOCUS"), ("11:30", "WRITE CLEARLY"), ("12:30", "MISSED CALL"), ("14:00", "NEW TEAMMATE"), ("17:00", "HANDOVER"))
    for i, (tm, q) in enumerate(plan):
        y = 54 + i * 13
        board += (f'<text x="333" y="{y}" font-family="Inter" font-weight="800" font-size="4.6" fill="{a}">{tm}</text>'
                  f'<text x="352" y="{y}" font-family="Inter" font-weight="700" font-size="4.6" fill="#3E4650">{q}</text>')
        if i < 3:
            board += f'<path d="M412 {y-3} L414 {y-1} L418 {y-5}" stroke="#3E8E6E" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
        if i < 6:
            board += f'<path d="M333 {y+4.5} L418 {y+4.5}" stroke="#E6E1D8" stroke-width="0.6"/>'
    board += ('<g transform="rotate(4 376 196)"><rect x="344" y="178" width="66" height="34" fill="#F8D0C8"/>'
              '<text x="377" y="191" font-family="Inter" font-weight="800" font-size="4.4" fill="#2E3440" text-anchor="middle">FOCUS 10-12</text>'
              '<text x="377" y="200" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">PLEASE DON\'T BOOK</text></g>'
              f'<circle cx="377" cy="179" r="1.8" fill="{t}"/>')
    # azulejo tile band behind the desk
    tiles = '<rect x="-10" y="250" width="460" height="28" fill="#F7F3EA"/>'
    for i in range(0, 34):
        x = -10 + i * 14
        tiles += (f'<rect x="{x}" y="250" width="14" height="14" fill="none" stroke="#D9D2C2" stroke-width="0.5"/><rect x="{x}" y="264" width="14" height="14" fill="none" stroke="#D9D2C2" stroke-width="0.5"/>'
                  f'<path d="M{x+7} 252 L{x+12} 257 L{x+7} 262 L{x+2} 257 Z M{x+7} 266 L{x+12} 271 L{x+7} 276 L{x+2} 271 Z" fill="{t}" opacity="0.85"/>'
                  f'<circle cx="{x+7}" cy="257" r="1.6" fill="#F7F3EA"/><circle cx="{x+7}" cy="271" r="1.6" fill="#F7F3EA"/>')
    desk = ('<path d="M-10 282 L450 282 L450 640 L-10 640 Z" fill="#6E4E36"/>'
            '<rect x="-10" y="276" width="460" height="10" fill="#573C29"/>'
            '<path d="M-10 300 L450 300 M-10 330 L450 330" stroke="#5E4230" stroke-width="1" opacity="0.6"/>')
    # laptop on a stand with a chat thread and a summary panel (left of the desk)
    lap = ('<path d="M44 280 L56 262 L66 262 L54 280 Z" fill="#8A939C"/>'
           '<rect x="14" y="204" width="100" height="62" rx="4" fill="#2E3440" transform="rotate(0)"/>'
           '<rect x="18" y="208" width="92" height="54" rx="2" fill="#F4F6F8"/>'
           '<rect x="18" y="208" width="22" height="54" fill="#4A3F6B"/>'
           + ''.join(f'<rect x="21" y="{214 + i*7}" width="16" height="3" rx="1.5" fill="#FFFFFF" opacity="{0.9 if i == 1 else 0.45}"/>' for i in range(6))
           + ''.join(f'<circle cx="46" cy="{215 + i*11}" r="2.6" fill="{col}"/><rect x="51" y="{213 + i*11}" width="{w}" height="2.6" rx="1.3" fill="#9AA3AE"/><rect x="51" y="{217 + i*11}" width="{w-10}" height="2.2" rx="1.1" fill="#C9CED6"/>' for i, (col, w) in enumerate((("#E8774A", 30), ("#2F5FA8", 26), ("#5E9C6A", 32))))
           + f'<rect x="84" y="211" width="24" height="34" rx="2" fill="#FFF6E8" stroke="{a}" stroke-width="0.8"/>'
           '<text x="96" y="218" font-family="Inter" font-weight="800" font-size="3.6" fill="#B5462E" text-anchor="middle">RECAP</text>'
           + ''.join(f'<rect x="87" y="{221 + i*5}" width="{18 - (i % 2) * 5}" height="2" rx="1" fill="#C9B79B"/>' for i in range(4))
           + '<rect x="18" y="252" width="64" height="8" rx="2" fill="#FFFFFF" stroke="#D9DEE6" stroke-width="0.6"/>'
           '<rect x="8" y="272" width="114" height="8" rx="2" fill="#B9C0C8"/><rect x="8" y="278" width="114" height="3" rx="1" fill="#8A939C"/>')
    # mug with the Quillmoor quill, notebook and pen (right of the desk)
    right = (f'<rect x="400" y="250" width="24" height="30" rx="4" fill="{t}"/><path d="M424 256 Q435 258 433 266 Q431 274 424 272" stroke="{t}" stroke-width="4" fill="none"/>'
             + _quill(412, 265, 0.7, col="#FFFFFF", ink="#FFFFFF")
             + '<path d="M406 246 Q409 240 406 234 M416 246 Q419 240 416 234" stroke="#FFFFFF" stroke-width="1.6" fill="none" opacity="0.6" stroke-linecap="round"/>'
             '<g transform="rotate(-6 368 272)"><rect x="346" y="262" width="44" height="16" rx="1.5" fill="#2E3440"/><rect x="348" y="262" width="40" height="3" fill="#FFFFFF"/>'
             f'<rect x="380" y="262" width="4" height="16" fill="{a}"/></g>')
    return f"""<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/><stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs>
        <rect width="{PW}" height="{PH}" fill="url(#w)"/>{glow}{win}{clocks}{shelf}{notes}{board}{tiles}{desk}{lap}{right}"""


def _shawl_cardigan_headphones(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; col = c["collar"]; cs = c["collar_shade"]; tee = c["tee"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    knit = ''.join(f'<path d="M{x} 500 L{x} 640" stroke="{sh}" stroke-width="2" stroke-dasharray="4 3" opacity="0.6"/>' for x in (70, 92, 114, 326, 348, 370))
    return f"""
    <defs><clipPath id="scT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#scT)">
      <path d="M168 446 Q220 476 272 446 L262 640 L178 640 Z" fill="{tee}"/>
      {knit}
      <rect x="30" y="626" width="380" height="14" fill="{sh}"/>
    </g>
    <path d="M186 452 Q220 474 254 452" stroke="#3E4652" stroke-width="5" fill="none"/>
    <path d="M168 446 C154 470 158 520 176 560 L198 640 L222 640 L200 560 C186 520 182 480 196 452 Z" fill="{col}"/>
    <path d="M272 446 C286 470 282 520 264 560 L242 640 L218 640 L240 560 C254 520 258 480 244 452 Z" fill="{col}"/>
    <path d="M196 452 C182 480 186 520 200 560 L222 640 M244 452 C258 480 254 520 240 560 L218 640" stroke="{cs}" stroke-width="3" fill="none"/>
    {''.join(f'<path d="M{170 + (y-460)*0.12:.1f} {y} Q{178 + (y-460)*0.12:.1f} {y+4} {186 + (y-460)*0.1:.1f} {y}" stroke="{cs}" stroke-width="1.4" fill="none"/><path d="M{270 - (y-460)*0.12:.1f} {y} Q{262 - (y-460)*0.12:.1f} {y+4} {254 - (y-460)*0.1:.1f} {y}" stroke="{cs}" stroke-width="1.4" fill="none"/>' for y in range(470, 560, 12))}
    <circle cx="232" cy="590" r="5" fill="#6E5238"/><circle cx="234" cy="620" r="5" fill="#6E5238"/>
    <rect x="300" y="566" width="40" height="34" rx="3" fill="{sh}"/><path d="M300 572 L340 572" stroke="{o}" stroke-width="2"/>
    <path d="M150 458 C160 448 176 444 188 446" stroke="#22262E" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M290 458 C280 448 264 444 252 446" stroke="#22262E" stroke-width="8" fill="none" stroke-linecap="round"/>
    <g transform="rotate(-18 168 478)"><rect x="150" y="458" width="34" height="42" rx="14" fill="#22262E"/><rect x="155" y="463" width="24" height="32" rx="11" fill="#3A404C"/><circle cx="167" cy="479" r="4" fill="{a}"/></g>
    <g transform="rotate(18 272 478)"><rect x="256" y="458" width="34" height="42" rx="14" fill="#22262E"/><rect x="261" y="463" width="24" height="32" rx="11" fill="#3A404C"/><circle cx="273" cy="479" r="4" fill="{a}"/></g>"""


def _centre_part_curtain(c):
    h = c["hair"]; hl = c["hair_light"]
    # straight black hair: short tapered sides, fuller top parted in the centre, two soft curtains sweeping to the temples
    sides = (f'<path d="M128 286 C122 262 124 240 134 224 C144 236 142 262 140 290 Z M312 286 C318 262 316 240 306 224 C296 236 298 262 300 290 Z" fill="{h}" opacity="0.7"/>')
    top = (f'<path d="M128 250 C118 184 162 130 220 128 C278 130 322 184 312 250 C304 232 292 220 278 214 '
           f'C262 214 244 206 230 194 L220 184 L210 194 C196 206 178 214 162 214 C148 220 136 232 128 250 Z" fill="{h}"/>')
    curtains = (f'<path d="M216 186 C198 206 178 222 150 232 C142 236 136 242 132 250 C140 226 152 212 170 204 C186 198 202 190 216 180 Z" fill="{h}"/>'
                f'<path d="M224 186 C242 206 262 222 290 232 C298 236 304 242 308 250 C300 226 288 212 270 204 C254 198 238 190 224 180 Z" fill="{h}"/>')
    strands = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity="0.8"/>' for d in (
        "M212 146 C196 160 182 180 166 202", "M228 146 C244 160 258 180 274 202", "M198 142 C176 154 158 174 146 204",
        "M242 142 C264 154 282 174 294 204", "M212 180 C196 196 176 208 156 216", "M228 180 C244 196 264 208 284 216"))
    part = f'<path d="M220 132 L220 182" stroke="{hl}" stroke-width="2" opacity="0.6"/>'
    return sides + top + curtains + strands + part


def _fennick_mark(x, y, k=1.0, col="#2F6B5E", ink="#F4EEE4"):
    # made-up Fennick Yard mark: a crane hook inside a roundel
    return (f'<g transform="translate({x} {y}) scale({k})"><circle r="9" fill="{col}"/>'
            f'<path d="M0 -6 L0 1 C0 5 -4.5 5 -4.5 2" stroke="{ink}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'<rect x="-2.5" y="-7.5" width="5" height="2.5" rx="1" fill="{ink}"/></g>')


def _warehouse_reception(c):
    a = c["accent"]; t = c["teal"]
    # exposed brick wall
    bricks = ''
    for row in range(0, 30):
        y = row * 9.5
        off = 0 if row % 2 else 11
        for i in range(-1, 21):
            x = i * 22 + off
            shade = ("#B5603F", "#A9553A", "#BE6A48", "#A04E36")[(row * 7 + i * 3) % 4]
            bricks += f'<rect x="{x}" y="{y:.1f}" width="20.5" height="8.2" rx="0.8" fill="{shade}"/>'
    wall = f'<rect width="{PW}" height="{PH}" fill="#D9C7B0"/>{bricks}'
    glow = '<circle cx="220" cy="250" r="190" fill="#FFF4E0" opacity="0.22"/>'
    # arched steel-framed warehouse window onto a cobbled yard (top left)
    win = ('<path d="M8 140 L8 54 C8 26 34 10 66 10 C98 10 124 26 124 54 L124 140 Z" fill="#E7DCCB"/>'
           '<defs><clipPath id="frw"><path d="M14 134 L14 56 C14 32 36 16 66 16 C96 16 118 32 118 56 L118 134 Z"/></clipPath>'
           '<linearGradient id="frsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FC2DE"/><stop offset="1" stop-color="#E9DCC6"/></linearGradient></defs>'
           '<g clip-path="url(#frw)"><rect x="14" y="16" width="104" height="118" fill="url(#frsky)"/>'
           '<rect x="14" y="78" width="46" height="56" fill="#8C4A34"/><path d="M14 78 L37 64 L60 78 Z" fill="#6E3A2A"/>'
           + ''.join(f'<rect x="{x}" y="{y}" width="8" height="10" fill="#F2D58A"/>' for x, y in ((22, 88), (42, 88), (22, 108), (42, 108)))
           + '<rect x="64" y="94" width="54" height="40" fill="#6F7E8C"/><rect x="72" y="104" width="14" height="30" fill="#4E5A66"/>'
           '<rect x="92" y="102" width="20" height="10" fill="#F2D58A"/>'
           '<path d="M60 40 L100 40 M96 40 L96 62 M96 62 C96 68 90 68 90 64" stroke="#3C4650" stroke-width="2" fill="none"/>'
           '<rect x="14" y="128" width="104" height="6" fill="#9A9184"/></g>'
           '<g stroke="#2E3A40" stroke-width="2.6" fill="none"><path d="M14 134 L14 56 C14 32 36 16 66 16 C96 16 118 32 118 56 L118 134 Z"/>'
           '<path d="M66 16 L66 134 M14 64 L118 64 M14 99 L118 99 M40 21 L40 134 M92 21 L92 134"/></g>'
           '<rect x="4" y="136" width="124" height="8" rx="2" fill="#8E8578"/>')
    # sign above the desk
    sign = (f'<rect x="150" y="12" width="140" height="44" rx="4" fill="#2E3A40"/><rect x="154" y="16" width="132" height="36" rx="3" fill="none" stroke="{a}" stroke-width="1"/>'
            + _fennick_mark(170, 34, 1.0, col=t, ink="#F4EEE4")
            + '<text x="236" y="33" font-family="Inter" font-weight="800" font-size="10" fill="#F4EEE4" text-anchor="middle" letter-spacing="1.4">FENNICK YARD</text>'
            f'<text x="236" y="45" font-family="Inter" font-weight="700" font-size="4.6" fill="{a}" text-anchor="middle" letter-spacing="0.8">RECEPTION · OFFICES · CAFE</text>')
    # pendant lamps on cords (outside the head area)
    lamps = ''.join(f'<path d="M{x} 0 L{x} {y}" stroke="#2E3A40" stroke-width="1.2"/><path d="M{x-11} {y+12} L{x-5} {y} L{x+5} {y} L{x+11} {y+12} Z" fill="#2E3A40"/>'
                    f'<ellipse cx="{x}" cy="{y+12}" rx="11" ry="2.6" fill="#F7D88C"/><circle cx="{x}" cy="{y+16}" r="14" fill="#FFE7A8" opacity="0.18"/>' for x, y in ((138, 64), (302, 64)))
    # sticky notes beside the head
    notes = ('<g transform="rotate(-5 146 112)"><rect x="128" y="94" width="38" height="36" fill="#FFF3B0"/>'
             '<text x="147" y="106" font-family="Inter" font-weight="800" font-size="4.4" fill="#2E3440" text-anchor="middle">FACTS?</text>'
             '<text x="147" y="114" font-family="Inter" font-weight="800" font-size="4.4" fill="#2E3440" text-anchor="middle">CHECK</text>'
             '<text x="147" y="122" font-family="Inter" font-weight="800" font-size="4.4" fill="#B5462E" text-anchor="middle">WITH OWEN</text></g>'
             '<g transform="rotate(5 294 112)"><rect x="275" y="94" width="38" height="36" fill="#CFE6F2"/>'
             '<text x="294" y="106" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">NO NAMES</text>'
             '<text x="294" y="114" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">OR PLATES</text>'
             '<text x="294" y="122" font-family="Inter" font-weight="800" font-size="4.2" fill="#B5462E" text-anchor="middle">IN AI</text></g>')
    # felt letter board of questions asked at the desk (right)
    board = ('<rect x="318" y="22" width="116" height="150" rx="3" fill="#6E4E36"/><rect x="323" y="27" width="106" height="140" fill="#2B2D31"/>'
             + ''.join(f'<path d="M323 {y} L429 {y}" stroke="#34373C" stroke-width="2.4"/>' for y in range(31, 167, 4))
             + '<text x="376" y="41" font-family="Inter" font-weight="800" font-size="5.6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">ASKED AT</text>'
             f'<text x="376" y="49" font-family="Inter" font-weight="800" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="0.8">THE DESK</text>')
    qs = ("LEAVE A MESSAGE?", "RUNNING LATE", "PARKING?", "BANK HOLIDAY?", "FORGOT MY PASS", "COVER FRIDAY?", "SHOW ME HOW?")
    for i, q in enumerate(qs):
        y = 64 + i * 14
        board += (f'<text x="330" y="{y}" font-family="Inter" font-weight="700" font-size="5" fill="#F4F1EA" letter-spacing="0.3">{q}</text>')
        if i < 3:
            board += f'<path d="M416 {y-3} L418 {y-1} L422 {y-5}" stroke="#7FD1B9" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
    # reception counter
    desk = (f'<rect x="-10" y="276" width="460" height="12" fill="#D8C3A0"/>'
            f'<path d="M-10 288 L450 288 L450 640 L-10 640 Z" fill="#C7AE86"/>'
            + ''.join(f'<path d="M{x} 288 L{x} 640" stroke="#B49A72" stroke-width="1.4"/>' for x in range(4, 450, 18))
            + f'<rect x="-10" y="300" width="460" height="8" fill="{t}"/>')
    # left of desk: visitor sign-in tablet on a stand, service bell
    left = ('<path d="M54 280 L62 262 L70 262 L66 280 Z" fill="#8A939C"/>'
            '<g transform="rotate(-8 60 238)"><rect x="26" y="212" width="66" height="50" rx="5" fill="#2E3440"/><rect x="30" y="216" width="58" height="42" rx="2" fill="#F4F6F8"/>'
            f'<rect x="30" y="216" width="58" height="9" fill="{t}"/>'
            '<text x="59" y="222.5" font-family="Inter" font-weight="800" font-size="4.2" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.6">SIGN IN</text>'
            '<rect x="35" y="229" width="48" height="6" rx="2" fill="#FFFFFF" stroke="#C9CED6" stroke-width="0.6"/>'
            '<rect x="35" y="238" width="48" height="6" rx="2" fill="#FFFFFF" stroke="#C9CED6" stroke-width="0.6"/>'
            f'<rect x="47" y="248" width="24" height="6" rx="3" fill="{a}"/></g>'
            '<ellipse cx="108" cy="278" rx="14" ry="3" fill="#8A6A3A"/><path d="M96 277 C96 264 120 264 120 277 Z" fill="#D9B45A"/>'
            '<circle cx="108" cy="263" r="2.2" fill="#D9B45A"/><path d="M101 270 Q104 266 108 266" stroke="#FFF4C8" stroke-width="1.4" fill="none"/>')
    # right of desk: plant, mug with the Fennick mark, pass cards
    right = ('<rect x="404" y="244" width="26" height="34" rx="3" fill="#E9E3D8"/>'
             + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="11" fill="#4E8B5A" transform="rotate({r} {x} {y})"/>' for x, y, r in ((410, 228, -25), (418, 222, 0), (426, 228, 25), (404, 238, -50), (432, 238, 50)))
             + f'<rect x="364" y="252" width="22" height="26" rx="4" fill="{t}"/><path d="M386 258 Q395 260 393 267 Q391 273 386 271" stroke="{t}" stroke-width="3.5" fill="none"/>'
             + _fennick_mark(375, 265, 0.55, col="#F4EEE4", ink=t)
             + '<g transform="rotate(-6 340 274)"><rect x="326" y="266" width="26" height="16" rx="2" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="0.6"/>'
             f'<rect x="326" y="266" width="26" height="4" rx="1" fill="{a}"/><text x="339" y="278" font-family="Inter" font-weight="800" font-size="4" fill="#2E3440" text-anchor="middle">VISITOR</text></g>')
    return f"""{wall}{glow}{win}{lamps}{sign}{notes}{board}{desk}{left}{right}"""


def _striped_shirt_waistcoat(c):
    o = c["outfit"]; sh = c["outfit_shade"]; a = c["accent"]; s = c["shirt"]; st = c["stripe"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    stripes = ''.join(f'<path d="M{x} 430 L{x + 30} 640" stroke="{st}" stroke-width="3"/>' for x in range(20, 420, 11))
    vest = ("M104 640 C100 560 112 500 150 462 L176 450 L208 560 L220 600 L232 560 L264 450 L290 462 C328 500 340 560 336 640 Z")
    return f"""
    <defs><clipPath id="sswT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{s}"/>
    <g clip-path="url(#sswT)">{stripes}
      <path d="{vest}" fill="{o}"/>
      <path d="M176 450 L208 560 L220 600 M264 450 L232 560 L220 600" stroke="{sh}" stroke-width="4" fill="none"/>
      <path d="M150 600 L192 600 M248 600 L290 600" stroke="{sh}" stroke-width="3"/>
      <path d="M150 600 L192 600 L190 606 L152 606 Z M248 600 L290 600 L288 606 L250 606 Z" fill="{sh}"/>
      <path d="M104 640 C100 560 112 500 150 462 M336 640 C340 560 328 500 290 462" stroke="{sh}" stroke-width="3" fill="none"/>
    </g>
    <path d="M198 450 L220 474 L242 450 L236 446 L220 462 L204 446 Z" fill="{c["skin"]}" opacity="0.55"/>
    <path d="M182 444 L212 470 L196 486 L174 456 Z M258 444 L228 470 L244 486 L266 456 Z" fill="{s}" stroke="#9AA6B2" stroke-width="1.2"/>
    <path d="M186 452 L206 470 M254 452 L234 470" stroke="{st}" stroke-width="2"/>
    {''.join(f'<circle cx="{220 + (y - 600) * 0.0:.0f}" cy="{y}" r="0" fill="none"/>' for y in ())}
    {''.join(f'<circle cx="{xl}" cy="{y}" r="4" fill="#C9A24A"/><circle cx="{xl}" cy="{y}" r="1.4" fill="#8A6A2A"/>' for xl, y in ((214, 584), (209, 566), (204, 548)))}
    <rect x="262" y="508" width="66" height="22" rx="3" fill="#C9A24A"/><rect x="264" y="510" width="62" height="18" rx="2" fill="#E2C27A"/>
    <text x="295" y="517" font-family="Inter" font-weight="800" font-size="4.2" fill="#3A2E14" text-anchor="middle" letter-spacing="0.5">FENNICK YARD</text>
    <text x="295" y="525" font-family="Inter" font-weight="800" font-size="4.8" fill="#3A2E14" text-anchor="middle">NADIA · RECEPTION</text>
    {_fennick_mark(150, 522, 0.85, col=a, ink="#FFFFFF")}"""


def _finger_wave_bob(c):
    h = c["hair"]; hl = c["hair_light"]
    # sleek black chin-length bob, deep side part on the viewer's right, sculpted S-waves across the crown
    top = (f'<path d="M122 330 C104 220 150 140 222 138 C294 138 338 214 320 330 C314 300 308 270 298 246 '
           f'C292 226 280 206 262 190 C238 200 210 214 184 234 C160 254 140 284 130 320 Z" fill="{h}"/>')
    sides = (f'<path d="M136 262 C118 300 114 346 120 380 C134 388 152 386 160 378 C150 346 148 306 156 272 Z" fill="{h}"/>'
             f'<path d="M302 250 C324 292 328 344 320 380 C306 388 288 386 280 378 C290 346 292 306 288 268 Z" fill="{h}"/>')
    waves = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="0.75"/>' for d, w in (
        ("M262 152 C244 164 254 180 236 192 C220 202 226 218 206 228", 3.2),
        ("M232 146 C210 156 222 174 200 186 C182 196 186 214 164 228", 3.2),
        ("M198 152 C178 164 186 182 166 196 C150 208 152 226 138 246", 3),
        ("M140 300 C132 320 140 342 132 362", 2.4), ("M304 290 C312 312 304 336 312 360", 2.4)))
    part = f'<path d="M262 150 C268 170 272 184 266 192" stroke="#000000" stroke-width="2" fill="none" opacity="0.35"/>'
    pin = (f'<g transform="rotate(-28 292 214)"><rect x="276" y="210" width="34" height="7" rx="3.5" fill="{c["accent"]}"/>'
           f'<circle cx="281" cy="213.5" r="2" fill="#FFFFFF" opacity="0.8"/></g>')
    return top + sides + waves + part + pin


def _finger_wave_bob_back(c):
    hd = c["hair_dark"]
    return (f'<path d="M118 280 C106 330 108 372 118 392 C136 398 156 394 164 384 L160 280 Z" fill="{hd}"/>'
            f'<path d="M322 280 C334 330 332 372 322 392 C304 398 284 394 276 384 L280 280 Z" fill="{hd}"/>')


def _wrenholt_crest(x, y, k=1.0, col="#2F6B4F", ink="#F4F1EA"):
    # made-up Wrenholt Borough Council crest: a small wren inside a shield
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-11 -12 L11 -12 L11 1 C11 9 5 13 0 15 C-5 13 -11 9 -11 1 Z" fill="{col}" stroke="{ink}" stroke-width="1.2"/>'
            + _wren(-1, 2, 0.62, col=ink) + '</g>')


def _council_policy_office(c):
    a = c["accent"]; g = c["lanyard"]; m = c["outfit"]
    wall = (f'<defs><linearGradient id="cpoW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/>'
            f'<stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs><rect width="{PW}" height="{PH}" fill="url(#cpoW)"/>'
            '<rect x="0" y="196" width="440" height="6" fill="#B9C2CA"/>')
    glow = '<circle cx="220" cy="250" r="190" fill="#FFFFFF" opacity="0.25"/>'
    # council sign (top centre, above the head)
    sign = (f'<rect x="140" y="10" width="160" height="50" rx="4" fill="{g}"/><rect x="144" y="14" width="152" height="42" rx="3" fill="none" stroke="{a}" stroke-width="1"/>'
            + _wrenholt_crest(160, 35, 1.0, col="#24543E", ink="#F4F1EA")
            + '<text x="230" y="29" font-family="Inter" font-weight="800" font-size="9.5" fill="#F4F1EA" text-anchor="middle" letter-spacing="1.2">WRENHOLT</text>'
            '<text x="230" y="39" font-family="Inter" font-weight="700" font-size="5.2" fill="#F4F1EA" text-anchor="middle" letter-spacing="1">BOROUGH COUNCIL</text>'
            f'<text x="230" y="50" font-family="Inter" font-weight="800" font-size="4.8" fill="{a}" text-anchor="middle" letter-spacing="0.7">POLICY &amp; CONSULTATION</text>')
    # bus-route map of a made-up town, pinned up (top left)
    routes = (('#D9534F', 'M18 112 C34 100 44 84 62 80 C80 76 92 60 110 46'),
              ('#2F7FC1', 'M16 56 C34 62 48 70 62 80 C76 90 90 100 112 104'),
              ('#E59A2E', 'M62 30 C60 50 64 64 62 80 C60 96 54 108 50 120'))
    bmap = ('<rect x="6" y="14" width="114" height="114" rx="2" fill="#FFFFFF" stroke="#A9B3BC" stroke-width="1"/>'
            '<rect x="10" y="24" width="106" height="100" fill="#F3F1E8"/>'
            '<path d="M10 92 C34 86 46 102 70 96 C92 90 100 108 116 104 L116 112 C100 116 90 98 70 104 C46 110 34 94 10 100 Z" fill="#9FC9E6"/>'
            '<ellipse cx="94" cy="72" rx="14" ry="9" fill="#BFDDB0"/><rect x="18" y="32" width="18" height="12" rx="2" fill="#E2DED2"/>'
            '<text x="63" y="21.5" font-family="Inter" font-weight="800" font-size="5" fill="#2E3440" text-anchor="middle" letter-spacing="0.6">WRENHOLT BUS ROUTES</text>'
            + ''.join(f'<path d="{d}" stroke="{col}" stroke-width="3.2" fill="none" stroke-linecap="round"/>' for col, d in routes)
            + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#FFFFFF" stroke="#2E3440" stroke-width="1.2"/>' for x, y in ((18, 112), (44, 88), (110, 46), (16, 56), (88, 98), (112, 104), (62, 30), (50, 120)))
            + '<circle cx="62" cy="80" r="4.6" fill="#FFFFFF" stroke="#2E3440" stroke-width="1.8"/>'
            '<rect x="66" y="56" width="28" height="9" rx="2" fill="#FFFFFF" stroke="#2E3440" stroke-width="0.6"/>'
            '<text x="80" y="62.4" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">TOWN CTR</text>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{col}"/>' for x, y, col in ((10, 18, "#D9534F"), (116, 18, "#2F7FC1"), (10, 124, "#E59A2E"), (116, 124, "#D9534F"))))
    # sticky notes either side of the head
    def note(x, y, rot, fill, lines):
        out = f'<g transform="rotate({rot} {x + 19} {y + 18})"><rect x="{x}" y="{y}" width="38" height="36" fill="{fill}"/>'
        for i, (t, col) in enumerate(lines):
            out += f'<text x="{x + 19}" y="{y + 13 + i * 8}" font-family="Inter" font-weight="800" font-size="4.6" fill="{col}" text-anchor="middle">{t}</text>'
        return out + '</g>'
    notes = (note(126, 76, -5, "#FFF3B0", (("APPROVED", "#2E3440"), ("TOOLS", "#2E3440"), ("ONLY", "#B5462E")))
             + note(276, 76, 5, "#CFE6F2", (("PEOPLE", "#2E3440"), ("DECIDE", "#B5462E")))
             + note(14, 146, -4, "#F7D3DC", (("KEEP IT", "#2E3440"), ("NEUTRAL", "#B5462E"))))
    # consultation board with the seven stages (right)
    board = ('<rect x="320" y="14" width="114" height="168" rx="3" fill="#FFFFFF" stroke="#A9B3BC" stroke-width="1.2"/>'
             f'<rect x="320" y="14" width="114" height="30" rx="3" fill="{m}"/><rect x="320" y="38" width="114" height="6" fill="{m}"/>'
             '<text x="377" y="26" font-family="Inter" font-weight="800" font-size="6" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">BUS NETWORK</text>'
             f'<text x="377" y="36" font-family="Inter" font-weight="800" font-size="6" fill="{a}" text-anchor="middle" letter-spacing="0.8">CONSULTATION</text>')
    stages = ("DRAFT", "PLAIN ENGLISH", "RESPONSES", "CHECK THEMES", "BRIEFING", "REPLIES", "HANDOVER")
    for i, st in enumerate(stages):
        y = 60 + i * 18
        board += (f'<circle cx="332" cy="{y - 2}" r="5" fill="{g if i < 3 else "#E3E7EA"}"/>'
                  f'<text x="332" y="{y}" font-family="Inter" font-weight="800" font-size="5" fill="{"#FFFFFF" if i < 3 else "#2E3440"}" text-anchor="middle">{i + 1}</text>'
                  f'<text x="342" y="{y}" font-family="Inter" font-weight="700" font-size="5.4" fill="#2E3440" letter-spacing="0.3">{st}</text>'
                  f'<path d="M342 {y + 5} L426 {y + 5}" stroke="#E3E7EA" stroke-width="1"/>')
        if i < 3:
            board += f'<path d="M416 {y - 3} L419 {y} L425 {y - 6}" stroke="{g}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # open-plan partitions with distant monitors (lower left / lower right)
    office = ('<rect x="0" y="222" width="92" height="54" fill="#8FA3A6"/><rect x="0" y="218" width="92" height="5" rx="2" fill="#6F8285"/>'
              '<rect x="18" y="204" width="30" height="20" rx="2" fill="#2E3440"/><rect x="20" y="206" width="26" height="15" fill="#9CC3D9"/>'
              '<rect x="348" y="222" width="92" height="54" fill="#8FA3A6"/><rect x="348" y="218" width="92" height="5" rx="2" fill="#6F8285"/>'
              '<rect x="392" y="204" width="30" height="20" rx="2" fill="#2E3440"/><rect x="394" y="206" width="26" height="15" fill="#B9D7C5"/>')
    desk = ('<rect x="-10" y="276" width="460" height="12" fill="#E6DCCB"/><path d="M-10 288 L450 288 L450 640 L-10 640 Z" fill="#CFC2AC"/>'
            f'<rect x="-10" y="288" width="460" height="6" fill="{g}"/>')
    # tray of paper consultation forms (left)
    tray = ('<rect x="14" y="252" width="76" height="6" rx="1" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="0.6" transform="rotate(-2 52 255)"/>'
            '<rect x="16" y="258" width="74" height="6" rx="1" fill="#F8F8F4" stroke="#C3C8CF" stroke-width="0.6"/>'
            '<path d="M10 262 L94 262 L90 280 L14 280 Z" fill="#3E4A56"/>'
            '<rect x="30" y="266" width="44" height="10" rx="1.5" fill="#FFFFFF"/>'
            '<text x="52" y="273.5" font-family="Inter" font-weight="800" font-size="5.4" fill="#2E3440" text-anchor="middle" letter-spacing="0.6">RESPONSES</text>')
    # mug with the crest, small plant (right)
    right = (f'<rect x="366" y="252" width="22" height="26" rx="4" fill="{m}"/><path d="M388 258 Q397 260 395 267 Q393 273 388 271" stroke="{m}" stroke-width="3.5" fill="none"/>'
             + _wrenholt_crest(377, 264, 0.45, col=g, ink="#F4F1EA")
             + '<rect x="406" y="250" width="24" height="28" rx="3" fill="#E9E3D8"/>'
             + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="10" fill="#4E8B5A" transform="rotate({r} {x} {y})"/>' for x, y, r in ((412, 236, -25), (418, 230, 0), (424, 236, 25))))
    return f"""{wall}{glow}{office}{sign}{bmap}{notes}{board}{desk}{tray}{right}"""


def _plum_collarless_blazer(c):
    o = c["outfit"]; sh = c["outfit_shade"]; pp = c["piping"]; bl = c["blouse"]; bs = c["blouse_shade"]; mo = c["motif"]; ly = c["lanyard"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    opening = "M174 448 Q220 468 266 448 C262 520 246 584 236 640 L204 640 C194 584 178 520 174 448 Z"
    # small printed motif on the blouse: teal dots and tiny four-petal flowers
    motifs = ''.join((f'<circle cx="{x}" cy="{y}" r="2.6" fill="{mo}"/>' if (i + j) % 2 else
                      f'<g transform="translate({x} {y})"><circle r="1.6" fill="#F7F2E6"/>' + ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="2" ry="2" fill="{mo}" opacity="0.8"/>' for dx, dy in ((0, -3.4), (3.4, 0), (0, 3.4), (-3.4, 0))) + '</g>')
                     for i, y in enumerate(range(462, 650, 16)) for j, x in enumerate(range(168 + (i % 2) * 8, 276, 16)))
    return f"""
    <defs><clipPath id="pcbT"><path d="{torso}"/></clipPath><clipPath id="pcbO"><path d="{opening}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#pcbT)">
      <path d="M34 640 L34 566 C38 522 66 494 98 482 L112 640 Z M406 640 L406 566 C402 522 374 494 342 482 L328 640 Z" fill="{sh}"/>
    </g>
    <path d="{opening}" fill="{bl}"/>
    <g clip-path="url(#pcbO)">{motifs}</g>
    <path d="M190 452 Q220 472 250 452" stroke="{bs}" stroke-width="3" fill="none"/>
    <path d="M174 448 C178 520 194 584 204 640 M266 448 C262 520 246 584 236 640" stroke="{pp}" stroke-width="4" fill="none"/>
    <path d="M176 452 C170 470 166 488 164 506 M264 452 C270 470 274 488 276 506" stroke="{sh}" stroke-width="2" fill="none" opacity="0.7"/>
    <rect x="96" y="566" width="48" height="5" rx="2" fill="{sh}"/>
    <rect x="298" y="566" width="48" height="5" rx="2" fill="{sh}"/>
    <circle cx="150" cy="514" r="6" fill="#D9B45A"/><circle cx="150" cy="514" r="3" fill="#F2DE9A"/>
    <path d="M200 454 C200 490 208 522 216 540 M240 454 C240 490 232 522 224 540" stroke="{ly}" stroke-width="5" fill="none"/>
    <path d="M200 462 C200 490 208 520 215 536 M240 462 C240 490 232 520 225 536" stroke="#FFFFFF" stroke-width="1" fill="none" stroke-dasharray="3 6" opacity="0.6"/>
    <rect x="214" y="536" width="12" height="10" rx="2" fill="#B8BEC6"/>
    <rect x="188" y="544" width="64" height="48" rx="5" fill="#FFFFFF" stroke="#C3C8CF" stroke-width="1.5"/>
    <rect x="188" y="544" width="64" height="12" rx="5" fill="{ly}"/><rect x="188" y="550" width="64" height="6" fill="{ly}"/>
    <text x="220" y="552.5" font-family="Inter" font-weight="800" font-size="5" fill="#FFFFFF" text-anchor="middle" letter-spacing="0.8">WRENHOLT</text>
    {_wrenholt_crest(201, 572, 0.55, col=ly, ink="#F4F1EA")}
    <text x="232" y="571" font-family="Inter" font-weight="800" font-size="7.6" fill="#2B3440" text-anchor="middle">MARYAM</text>
    <text x="232" y="580" font-family="Inter" font-weight="700" font-size="4.4" fill="#5D6872" text-anchor="middle" letter-spacing="0.6">POLICY</text>
    <rect x="194" y="585" width="52" height="3" rx="1.5" fill="{c["accent"]}"/>"""


def _silver_streak_layers(c):
    h = c["hair"]; hl = c["hair_light"]; sv = c["silver"]
    # shoulder-length layered hair, deep side part on the viewer's left, a silver streak sweeping from the parting
    crown = (f'<path d="M120 300 C100 190 158 128 222 128 C292 128 344 192 320 300 C316 262 306 236 292 220 '
             f'L180 218 C160 230 142 258 132 300 Z" fill="{h}"/>')
    sweep = (f'<path d="M180 146 C236 128 306 156 318 236 C298 210 262 202 230 210 C204 218 184 238 166 262 C170 220 172 180 180 146 Z" fill="{h}"/>')
    sides = (f'<path d="M132 248 C108 296 102 360 110 414 L122 426 L130 410 L142 422 L150 404 C146 360 146 312 152 270 Z" fill="{h}"/>'
             f'<path d="M310 240 C334 294 340 360 330 414 L318 426 L310 410 L298 422 L290 404 C296 360 296 312 290 262 Z" fill="{h}"/>')
    shine = ''.join(f'<path d="{d}" stroke="{hl}" stroke-width="3" fill="none" opacity="0.8" stroke-linecap="round"/>' for d in (
        "M204 160 C240 152 286 170 304 208", "M140 300 C134 336 134 372 138 404", "M306 296 C314 336 314 372 310 404"))
    streak = (f'<path d="M182 148 C222 138 270 150 296 182 C306 196 312 212 315 228 C302 210 284 198 262 192 C238 178 214 172 186 172 Z" fill="{sv}" opacity="0.8"/>'
              f'<path d="M186 160 C222 156 262 166 292 194" stroke="{h}" stroke-width="1.4" fill="none" opacity="0.35" stroke-linecap="round"/>'
              f'<path d="M190 156 C228 150 268 164 300 204" stroke="#FFFFFF" stroke-width="1.6" fill="none" opacity="0.6" stroke-linecap="round"/>'
              f'<path d="M196 166 C230 166 262 180 290 206" stroke="{h}" stroke-width="1.6" fill="none" opacity="0.45" stroke-linecap="round"/>')
    part = f'<path d="M180 146 C176 178 174 214 174 250" stroke="#000000" stroke-width="2" fill="none" opacity="0.3" stroke-linecap="round"/>'
    return crown + sweep + sides + shine + streak + part


def _silver_streak_layers_back(c):
    hd = c["hair_dark"]
    return (f'<path d="M124 240 C100 300 98 380 108 438 L122 444 L132 430 L146 442 L160 420 L166 300 Z" fill="{hd}"/>'
            f'<path d="M316 240 C340 300 342 380 332 438 L318 444 L308 430 L294 442 L280 420 L274 300 Z" fill="{hd}"/>')


def _shuttle(x, y, k=1.0, col="#D9B45A", thread="#F4EEE4"):
    # made-up Kestlebury emblem: a weaver's shuttle with a trailing thread
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-16 0 C-10 -6 10 -6 16 0 C10 6 -10 6 -16 0 Z" fill="{col}"/>'
            f'<ellipse cx="0" cy="0" rx="6" ry="2.2" fill="{thread}" opacity="0.9"/>'
            f'<path d="M-16 0 C-22 6 -18 12 -10 12 C-2 12 4 16 2 22" stroke="{thread}" stroke-width="1.4" fill="none"/></g>')


def _museum_workroom(c):
    a = c["accent"]; silk = c["silk"]; ss = c["silk_shade"]; gd = c["gold"]; o = c["outfit"]
    wall = (f'<defs><linearGradient id="mwW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/>'
            f'<stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs><rect width="{PW}" height="{PH}" fill="url(#mwW)"/>'
            '<rect x="0" y="198" width="440" height="5" fill="#B6AE9C"/>')
    glow = '<circle cx="220" cy="250" r="190" fill="#FFFFFF" opacity="0.22"/>'
    sign = (f'<rect x="140" y="10" width="160" height="50" rx="3" fill="#2E3A4A"/><rect x="144" y="14" width="152" height="42" rx="2" fill="none" stroke="{gd}" stroke-width="0.9"/>'
            + _shuttle(162, 33, 0.7, col=gd, thread="#F4EEE4")
            + '<text x="230" y="28" font-family="Inter" font-weight="800" font-size="9.5" fill="#F4EEE4" text-anchor="middle" letter-spacing="1.2">KESTLEBURY</text>'
            '<text x="230" y="38.5" font-family="Inter" font-weight="700" font-size="5" fill="#F4EEE4" text-anchor="middle" letter-spacing="0.8">MUSEUM &amp; ART GALLERY</text>'
            f'<text x="230" y="50" font-family="Inter" font-weight="800" font-size="4.8" fill="{gd}" text-anchor="middle" letter-spacing="0.8">EXHIBITIONS · WORKROOM</text>')
    # exhibition poster (top left)
    threads = ''.join(f'<path d="M14 {78 + i * 6} C40 {70 + i * 6} 70 {90 + i * 6} 112 {80 + i * 6}" stroke="{col}" stroke-width="2.2" fill="none" opacity="0.9"/>'
                      for i, col in enumerate((gd, "#E07A5F", "#F4EEE4", "#7FA6D1", gd)))
    poster = ('<rect x="8" y="14" width="110" height="118" rx="2" fill="#2E3A4A"/>'
              f'<rect x="12" y="18" width="102" height="110" fill="{silk}"/>'
              '<text x="63" y="36" font-family="Inter" font-weight="800" font-size="12" fill="#F4EEE4" text-anchor="middle" letter-spacing="1">THREADS</text>'
              f'<text x="63" y="48" font-family="Inter" font-weight="700" font-size="6.4" fill="{gd}" text-anchor="middle" letter-spacing="1">OF KESTLEBURY</text>'
              + threads
              + _shuttle(63, 114, 0.8, col=gd, thread="#F4EEE4")
              + '<text x="63" y="126" font-family="Inter" font-weight="700" font-size="4.2" fill="#F4EEE4" text-anchor="middle" letter-spacing="0.6">NEW EXHIBITION · GALLERY 3</text>')
    def note(x, y, rot, fill, lines):
        out = f'<g transform="rotate({rot} {x + 19} {y + 18})"><rect x="{x}" y="{y}" width="38" height="36" fill="{fill}"/>'
        for i, (t, col) in enumerate(lines):
            out += f'<text x="{x + 19}" y="{y + 12 + i * 8}" font-family="Inter" font-weight="800" font-size="4.6" fill="{col}" text-anchor="middle">{t}</text>'
        return out + '</g>'
    notes = (note(126, 78, -5, "#FFF3B0", (("FACTS", "#2E3440"), ("FROM THE", "#2E3440"), ("RECORD", "#B5462E")))
             + note(276, 78, 5, "#CFE6F2", (("RIGHTS?", "#2E3440"), ("ASK", "#2E3440"), ("BETHAN", "#B5462E"))))
    # label proofs pinned in three sizes (left, under the poster)
    proofs = ('<rect x="8" y="140" width="110" height="74" rx="2" fill="#B99A72"/><rect x="11" y="143" width="104" height="68" fill="#C9AC84"/>'
              '<rect x="15" y="147" width="54" height="20" fill="#FFFFFF"/><rect x="19" y="151" width="40" height="4" fill="#2E3440"/><rect x="19" y="159" width="30" height="2.5" fill="#9AA3AD"/>'
              '<rect x="15" y="171" width="44" height="36" fill="#FFFFFF"/>' + ''.join(f'<rect x="19" y="{176 + i * 5}" width="{34 - (i % 3) * 5}" height="2" fill="#9AA3AD"/>' for i in range(6))
              + '<rect x="63" y="171" width="48" height="36" fill="#FFFFFF"/>' + ''.join(f'<rect x="67" y="{176 + i * 8}" width="{38 - (i % 2) * 8}" height="4" fill="#2E3440"/>' for i in range(4))
              + ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="#D9534F"/>' for x, y in ((42, 148), (37, 172), (87, 148), (87, 172)))
              + '<g transform="rotate(6 92 154)"><rect x="76" y="146" width="34" height="16" fill="#C8E6C0"/>'
              '<text x="93" y="156.5" font-family="Inter" font-weight="800" font-size="4.6" fill="#2E3440" text-anchor="middle">CHECKED: H.</text></g>')
    # the loaned banner on a sloping padded display board (right)
    banner = ('<rect x="322" y="12" width="114" height="6" rx="3" fill="#6B4A2E"/><circle cx="322" cy="15" r="4.5" fill="#B88A3E"/><circle cx="436" cy="15" r="4.5" fill="#B88A3E"/>'
              f'<path d="M328 18 L430 18 L430 150 L404 166 L379 152 L354 166 L328 150 Z" fill="{silk}"/>'
              f'<path d="M334 24 L424 24 L424 146 L404 158 L379 146 L354 158 L334 146 Z" fill="none" stroke="{gd}" stroke-width="2.4"/>'
              f'<path d="M328 18 L344 18 L344 156 L328 150 Z" fill="{ss}" opacity="0.5"/>'
              f'<path d="M400 18 L414 18 L414 150 L404 156 L400 150 Z" fill="{ss}" opacity="0.35"/>'
              f'<circle cx="379" cy="78" r="26" fill="{ss}" stroke="{gd}" stroke-width="2"/>'
              + _shuttle(379, 72, 1.1, col=gd, thread="#F4EEE4")
              + f'<path d="M360 92 L398 92 M364 98 L394 98" stroke="{gd}" stroke-width="1.6"/>'
              f'<text x="379" y="122" font-family="Inter" font-weight="800" font-size="6.6" fill="{gd}" text-anchor="middle" letter-spacing="1.2">UNITY</text>'
              f'<text x="379" y="132" font-family="Inter" font-weight="700" font-size="4.4" fill="{gd}" text-anchor="middle" letter-spacing="1">&amp; STRENGTH</text>'
              '<path d="M412 28 L418 36 L414 40" stroke="#E8D6B8" stroke-width="1.4" fill="none"/>'
              '<path d="M408 18 C406 30 410 46 404 60" stroke="#6B2020" stroke-width="0.8" fill="none" opacity="0.6"/>'
              # loan tag tied to the pole
              '<path d="M432 18 L428 40" stroke="#8C7B5E" stroke-width="0.8"/>'
              '<g transform="rotate(-8 420 50)"><path d="M408 40 L432 40 L432 58 L408 58 L404 49 Z" fill="#F4EEE4" stroke="#8C7B5E" stroke-width="0.6"/>'
              '<circle cx="408" cy="49" r="1.4" fill="#8C7B5E"/>'
              '<text x="420" y="47.5" font-family="Inter" font-weight="800" font-size="3.8" fill="#2E3440" text-anchor="middle">LOAN</text>'
              '<text x="420" y="54" font-family="Inter" font-weight="700" font-size="3.4" fill="#5D6872" text-anchor="middle">MARSH</text></g>')
    # shelf of grey archive boxes (right, mid)
    shelf = ('<rect x="330" y="236" width="110" height="5" fill="#8C7B5E"/>'
             '<rect x="336" y="206" width="34" height="30" fill="#A7ADB3"/><rect x="372" y="210" width="30" height="26" fill="#9AA0A7"/><rect x="404" y="204" width="34" height="32" fill="#B0B6BC"/>'
             '<rect x="340" y="214" width="26" height="12" fill="#F4EEE4"/>'
             '<text x="353" y="219" font-family="Inter" font-weight="800" font-size="3.6" fill="#2E3440" text-anchor="middle">LOAN –</text>'
             '<text x="353" y="224" font-family="Inter" font-weight="800" font-size="3.6" fill="#2E3440" text-anchor="middle">MARSH</text>'
             '<rect x="408" y="212" width="26" height="9" fill="#F4EEE4"/><text x="421" y="218.5" font-family="Inter" font-weight="700" font-size="3.6" fill="#2E3440" text-anchor="middle">TISSUE</text>')
    desk = ('<rect x="-10" y="276" width="460" height="12" fill="#D9CDB6"/><path d="M-10 288 L450 288 L450 640 L-10 640 Z" fill="#BFAF94"/>'
            f'<rect x="-10" y="288" width="460" height="5" fill="#2E3A4A"/>')
    # condition report clipboard and cotton gloves (left of desk)
    left = ('<g transform="rotate(-6 50 262)"><rect x="22" y="236" width="56" height="44" rx="3" fill="#8C6A44"/><rect x="26" y="242" width="48" height="36" fill="#FFFFFF"/>'
            '<rect x="40" y="232" width="20" height="8" rx="2" fill="#9AA3AD"/>'
            '<text x="50" y="249" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">CONDITION</text>'
            + ''.join(f'<rect x="30" y="{254 + i * 5}" width="4" height="3" fill="none" stroke="#2E3440" stroke-width="0.6"/><rect x="37" y="{255 + i * 5}" width="{28 - i * 3}" height="1.6" fill="#9AA3AD"/>' for i in range(4))
            + '</g>'
            )
    # mug and a small do-not-touch sign (right of desk)
    right = (f'<rect x="356" y="252" width="22" height="26" rx="4" fill="{o}"/><path d="M378 258 Q387 260 385 267 Q383 273 378 271" stroke="{o}" stroke-width="3.5" fill="none"/>'
             + _shuttle(367, 264, 0.42, col=gd, thread="#F4EEE4")
             + '<path d="M396 278 L404 252 L432 252 L424 278 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="0.8"/>'
             '<text x="414" y="262" font-family="Inter" font-weight="800" font-size="4" fill="#B5462E" text-anchor="middle">PLEASE</text>'
             '<text x="413" y="268" font-family="Inter" font-weight="800" font-size="4" fill="#2E3440" text-anchor="middle">DO NOT</text>'
             '<text x="412" y="274" font-family="Inter" font-weight="800" font-size="4" fill="#2E3440" text-anchor="middle">TOUCH</text>')
    return f"""{wall}{glow}{sign}{poster}{notes}{proofs}{banner}{shelf}{desk}{left}{right}"""


def _tweed_jacket_knit_tie(c):
    o = c["outfit"]; sh = c["outfit_shade"]; fl = c["fleck"]; a = c["accent"]; sht = c["shirt"]; ck = c["check"]; tie = c["tie"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    # herringbone texture: short alternating diagonals in columns
    herring = ''.join(f'<path d="M{x} {y} l5 6 M{x + 6} {y + 6} l5 -6" stroke="{fl}" stroke-width="1.1" opacity="0.45"/>'
                      for x in range(30, 412, 12) for y in range(446, 644, 9))
    gingham = (''.join(f'<rect x="{x}" y="440" width="4" height="200" fill="{ck}" opacity="0.45"/>' for x in range(170, 272, 8))
               + ''.join(f'<rect x="168" y="{y}" width="106" height="4" fill="{ck}" opacity="0.45"/>' for y in range(444, 640, 8)))
    return f"""
    <defs><clipPath id="twT"><path d="{torso}"/></clipPath><clipPath id="twS"><path d="M172 446 Q220 470 268 446 L256 640 L184 640 Z"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#twT)">{herring}
      <path d="M172 446 Q220 470 268 446 L256 640 L184 640 Z" fill="{sht}"/>
      <path d="M92 500 C88 560 90 600 96 640 M348 500 C352 560 350 600 344 640" stroke="{sh}" stroke-width="3" fill="none"/>
    </g>
    <g clip-path="url(#twS)">{gingham}</g>
    <path d="M196 450 L220 476 L244 450 L238 444 L220 462 L202 444 Z" fill="{sht}" stroke="#AFC3DA" stroke-width="1"/>
    <path d="M211 466 L229 466 L226 480 L214 480 Z" fill="{tie}"/>
    <path d="M214 480 L226 480 L230 596 L220 600 L210 596 Z" fill="{tie}"/>
    {''.join(f'<path d="M{213 - (y-484)*0.035:.1f} {y} L{227 + (y-484)*0.035:.1f} {y}" stroke="#000000" stroke-width="1" opacity="0.2"/>' for y in range(488, 596, 5))}
    <path d="M176 446 L206 540 L186 640 L150 640 L148 560 L136 520 L160 508 L150 484 Z" fill="{o}"/>
    <path d="M264 446 L234 540 L254 640 L290 640 L292 560 L304 520 L280 508 L290 484 Z" fill="{o}"/>
    <defs><clipPath id="twL"><path d="M176 446 L206 540 L186 640 L150 640 L148 560 L136 520 L160 508 L150 484 Z M264 446 L234 540 L254 640 L290 640 L292 560 L304 520 L280 508 L290 484 Z"/></clipPath></defs>
    <g clip-path="url(#twL)">{herring}</g>
    <path d="M176 446 L150 484 L160 508 L136 520 L196 600 M264 446 L290 484 L280 508 L304 520 L244 600" stroke="{sh}" stroke-width="3" fill="none" stroke-linejoin="round"/>
    <path d="M150 484 L160 508 L136 520 Z M290 484 L280 508 L304 520 Z" fill="{sh}" opacity="0.6"/>
    <circle cx="214" cy="618" r="4" fill="#6B4A2E"/>
    <path d="M300 556 L338 556" stroke="{sh}" stroke-width="2.5"/>
    {''.join(f'<rect x="{x}" y="{y}" width="6.5" height="18" rx="3.2" fill="#FAFAF6" stroke="#C9C6BC" stroke-width="0.8" transform="rotate({r} {x + 3} {y + 18})"/>' for x, y, r in ((306, 538, -14), (313, 535, -5), (320, 535, 4), (327, 538, 13)))}
    <g transform="translate(156 532)"><circle r="9" fill="#2E3A4A" stroke="{a}" stroke-width="1.4"/></g>
    {_shuttle(156, 531, 0.42, col=a, thread="#F4EEE4")}
    <rect x="296" y="580" width="74" height="30" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="296" y="580" width="74" height="9" rx="4" fill="#2E3A4A"/><rect x="296" y="585" width="74" height="4" fill="#2E3A4A"/>
    <text x="333" y="587" font-family="Inter" font-weight="800" font-size="4.4" fill="{a}" text-anchor="middle" letter-spacing="0.6">KESTLEBURY</text>
    <text x="333" y="599" font-family="Inter" font-weight="800" font-size="7.4" fill="#2B3440" text-anchor="middle">ELIAS</text>
    <text x="333" y="606" font-family="Inter" font-weight="700" font-size="4" fill="#5A6472" text-anchor="middle" letter-spacing="0.4">EXHIBITIONS</text>"""


def _silver_swept_back(c):
    h = c["hair"]; hl = c["hair_light"]; hd = c["hair_dark"]
    # silver hair combed straight back from a slightly high forehead, fuller at the back of the crown, short neat sides
    top = (f'<path d="M130 276 C120 214 142 162 184 142 C204 132 236 130 258 138 C298 152 322 200 312 276 '
           f'C308 252 302 236 294 226 C286 214 272 206 256 204 C238 200 222 200 206 202 C186 204 170 210 158 222 C146 236 136 254 134 270 Z" fill="{h}"/>')
    sides = (f'<path d="M130 276 C126 258 128 240 136 226 C140 242 140 262 138 290 C134 288 131 283 130 276 Z" fill="{hd}" opacity="0.6"/>'
             f'<path d="M312 276 C316 258 314 240 306 226 C302 242 302 262 304 290 C308 288 311 283 312 276 Z" fill="{hd}" opacity="0.6"/>')
    combs = ''.join(f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="0.85"/>' for d, col, w in (
        ("M168 214 C176 186 194 162 224 150", hl, 3), ("M196 204 C204 180 222 160 252 152", hl, 3), ("M228 202 C238 182 256 166 282 166", hl, 3),
        ("M256 206 C268 190 284 184 300 196", hl, 2.5), ("M152 232 C156 206 168 186 186 172", hd, 2), ("M212 204 C220 184 236 168 262 160", hd, 1.8),
        ("M244 206 C254 190 268 180 288 178", hd, 1.6)))
    return top + sides + combs


def _larch_cone(x, y, k=1.0, col="#C98A3E", ink="#2F4A3A"):
    # made-up Larchmoor emblem: a small larch cone on a twig with a needle tuft
    scales = ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="4.2" ry="3.2" fill="{col}" stroke="{ink}" stroke-width="0.7"/>'
                     for dx, dy in ((-3, 6), (3, 6), (0, 2), (-3.5, -1), (3.5, -1), (0, -4.5)))
    tuft = ''.join(f'<path d="M0 -9 L{dx} {dy}" stroke="{ink}" stroke-width="1.1" stroke-linecap="round"/>'
                   for dx, dy in ((-7, -14), (-3.5, -16), (0, -17), (3.5, -16), (7, -14)))
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-12 -9 L12 -9" stroke="{ink}" stroke-width="1.4" stroke-linecap="round"/>'
            f'{tuft}{scales}</g>')


def _fab_shop(c):
    a = c["accent"]; gr = c["sign"]; o = c["outfit"]
    ribs = ''.join(f'<rect x="{x}" y="0" width="6" height="276" fill="#000000" opacity="0.06"/><rect x="{x + 6}" y="0" width="2" height="276" fill="#FFFFFF" opacity="0.12"/>'
                   for x in range(0, 440, 22))
    wall = (f'<defs><linearGradient id="fbW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/>'
            f'<stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs><rect width="{PW}" height="{PH}" fill="url(#fbW)"/>{ribs}')
    glow = '<circle cx="220" cy="250" r="190" fill="#FFFFFF" opacity="0.18"/>'
    sign = (f'<rect x="140" y="10" width="160" height="50" rx="3" fill="{gr}"/><rect x="144" y="14" width="152" height="42" rx="2" fill="none" stroke="{a}" stroke-width="0.9"/>'
            + _larch_cone(163, 37, 0.85, col=a, ink="#F4EEE4")
            + '<text x="232" y="28" font-family="Inter" font-weight="800" font-size="10" fill="#F4EEE4" text-anchor="middle" letter-spacing="1.2">LARCHMOOR</text>'
            '<text x="232" y="38.5" font-family="Inter" font-weight="700" font-size="5.4" fill="#F4EEE4" text-anchor="middle" letter-spacing="1.4">FABRICATION</text>'
            f'<text x="232" y="50" font-family="Inter" font-weight="800" font-size="4.6" fill="{a}" text-anchor="middle" letter-spacing="0.6">GATES · RAILINGS · REPAIRS</text>')
    # whiteboard with the job and the seven steps (top left)
    steps = ("PREP", "TACK", "ROOT", "FILL", "THE LINE", "CAP", "INSPECT")
    rows = ''
    for i, s in enumerate(steps):
        y = 52 + i * 11
        rows += f'<rect x="16" y="{y - 6}" width="7" height="7" fill="none" stroke="#2E3440" stroke-width="0.8"/>'
        if i < 3:
            rows += f'<path d="M17 {y - 3} L19.5 {y} L24 {y - 8}" stroke="#2E8B57" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
        rows += f'<text x="28" y="{y}" font-family="Inter" font-weight="800" font-size="6" fill="{"#B5462E" if s == "THE LINE" else "#2E3440"}">{s}</text>'
    board = ('<rect x="6" y="12" width="114" height="134" rx="3" fill="#9AA3AD"/><rect x="10" y="16" width="106" height="126" fill="#FBFBF8"/>'
             '<text x="63" y="28" font-family="Inter" font-weight="800" font-size="6.2" fill="#2B5DA8" text-anchor="middle">SUNITA · GATE</text>'
             '<text x="63" y="37" font-family="Inter" font-weight="700" font-size="5" fill="#2B5DA8" text-anchor="middle">+ 2 RAILING PANELS</text>'
             + rows +
             # little gate sketch in marker
             '<g stroke="#2E3440" stroke-width="1" fill="none"><rect x="78" y="58" width="32" height="40"/>'
             + ''.join(f'<path d="M{x} 58 L{x} 98"/>' for x in (86, 94, 102))
             + '<path d="M78 70 L110 70 M78 88 L110 88"/><path d="M86 56 L86 52 M94 56 L94 52 M102 56 L102 52"/></g>'
             '<text x="94" y="106" font-family="Inter" font-weight="700" font-size="4" fill="#5D6872" text-anchor="middle">SIZES: MY TAPE</text>'
             '<rect x="18" y="138" width="22" height="3" rx="1.5" fill="#2B5DA8"/><rect x="44" y="138" width="22" height="3" rx="1.5" fill="#D9534F"/>')
    def note(x, y, rot, fill, lines):
        out = f'<g transform="rotate({rot} {x + 19} {y + 18})"><rect x="{x}" y="{y}" width="38" height="36" fill="{fill}"/>'
        for i, (t, col) in enumerate(lines):
            out += f'<text x="{x + 19}" y="{y + 12 + i * 8}" font-family="Inter" font-weight="800" font-size="4.6" fill="{col}" text-anchor="middle">{t}</text>'
        return out + '</g>'
    notes = (note(126, 76, -5, "#FFF3B0", (("CHECK IT", "#2E3440"), ("LIKE", "#2E3440"), ("A WELD", "#B5462E")))
             + note(276, 76, 5, "#FFD3B8", (("WPS?", "#B5462E"), ("NOT A", "#2E3440"), ("CHATBOT", "#2E3440"))))
    # steel bar stock on a wall rack (left, under the board)
    rack = ('<rect x="10" y="160" width="6" height="104" fill="#4A525C"/><rect x="108" y="160" width="6" height="104" fill="#4A525C"/>'
            + ''.join(f'<rect x="6" y="{y}" width="112" height="3" fill="#3A414A"/>' for y in (184, 222, 260))
            + ''.join(f'<rect x="{2 + j * 3}" y="{y - h}" width="118" height="{h}" rx="1" fill="{col}"/>'
                      for y, bars in ((184, ((5, "#7E8790"), (4, "#69727C"), (6, "#8D96A0"))), (222, ((8, "#5E666F"), (5, "#7E8790"), (4, "#9AA3AD"))), (260, ((10, "#6E767F"), (6, "#848D97"))))
                      for j, (h, col) in enumerate(bars) for _ in [0] if True)
            + '<rect x="40" y="190" width="44" height="12" fill="#F4EEE4"/><text x="62" y="198.5" font-family="Inter" font-weight="800" font-size="5" fill="#2E3440" text-anchor="middle">FLAT BAR</text>')
    # extraction arm and hood, welding helmet on a hook (right)
    right = ('<circle cx="430" cy="22" r="7" fill="#3A414A"/>'
             '<path d="M430 22 L388 70 L404 128" stroke="#E8B530" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
             '<path d="M430 22 L388 70 L404 128" stroke="#2E3440" stroke-width="12" fill="none" stroke-dasharray="2 6" opacity="0.35"/>'
             '<circle cx="388" cy="70" r="7" fill="#3A414A"/>'
             '<path d="M384 128 L424 128 L436 160 L372 160 Z" fill="#E8B530" stroke="#B88A1E" stroke-width="1.2"/>'
             '<ellipse cx="404" cy="160" rx="32" ry="5" fill="#2E3440"/>'
             '<text x="404" y="148" font-family="Inter" font-weight="800" font-size="5" fill="#2E3440" text-anchor="middle">EXTRACTION</text>'
             # helmet
             '<circle cx="356" cy="182" r="3" fill="#3A414A"/>'
             '<path d="M336 196 C336 180 376 180 376 196 L378 236 C378 250 334 250 334 236 Z" fill="#2B3038"/>'
             '<rect x="342" y="204" width="28" height="12" rx="2" fill="#2E6B5E" stroke="#11151A" stroke-width="2"/>'
             '<rect x="345" y="206" width="9" height="3" fill="#FFFFFF" opacity="0.35"/>'
             f'<circle cx="345" cy="230" r="5" fill="{a}"/>' + _larch_cone(345, 231, 0.3, col="#F4EEE4", ink="#2F4A3A")
             # leather gloves hanging
             + '<circle cx="410" cy="182" r="2.5" fill="#3A414A"/>'
             '<path d="M402 186 L418 186 L422 214 L426 238 L420 240 L416 222 L414 244 L408 244 L406 222 L402 240 L397 238 L400 214 Z" fill="#C28A52" stroke="#8E5E32" stroke-width="1"/>'
             '<rect x="400" y="186" width="20" height="14" fill="#A8743E"/>')
    bench = ('<rect x="-10" y="274" width="460" height="14" fill="#5A626B"/><rect x="-10" y="274" width="460" height="3" fill="#8A939C"/>'
             '<path d="M-10 288 L450 288 L450 640 L-10 640 Z" fill="#8E98A1"/>'
             f'<rect x="-10" y="288" width="460" height="5" fill="{gr}"/>')
    # cutting-list clipboard and a soapstone marker (left of bench)
    left = ('<g transform="rotate(-6 50 258)"><rect x="22" y="232" width="56" height="46" rx="3" fill="#8C6A44"/><rect x="26" y="238" width="48" height="38" fill="#FFFFFF"/>'
            '<rect x="40" y="228" width="20" height="8" rx="2" fill="#9AA3AD"/>'
            '<text x="50" y="245" font-family="Inter" font-weight="800" font-size="4.4" fill="#2E3440" text-anchor="middle">CUT LIST</text>'
            + ''.join(f'<rect x="30" y="{250 + i * 5}" width="{22 - (i % 2) * 6}" height="1.6" fill="#9AA3AD"/><rect x="58" y="{250 + i * 5}" width="10" height="1.6" fill="#2E3440"/>'
                      + f'<path d="M70 {249 + i * 5} l1.5 2 l3 -4" stroke="#2E8B57" stroke-width="0.9" fill="none"/>' for i in range(5))
            + '</g>'
            '<rect x="88" y="268" width="26" height="5" rx="1" fill="#F2F0EA" transform="rotate(-10 100 270)"/>')
    # tape measure and mug (right of bench)
    right2 = ('<rect x="336" y="252" width="28" height="24" rx="6" fill="#F2C230" stroke="#B8901A" stroke-width="1.2"/><circle cx="350" cy="264" r="6" fill="#2E3440"/>'
              '<path d="M364 270 L390 272" stroke="#F2E7A0" stroke-width="3"/>'
              f'<rect x="398" y="250" width="22" height="26" rx="4" fill="{o}"/><path d="M420 256 Q429 258 427 265 Q425 271 420 269" stroke="{o}" stroke-width="3.5" fill="none"/>'
              + _larch_cone(409, 264, 0.45, col=a, ink="#F4EEE4"))
    return f"""{wall}{glow}{sign}{board}{notes}{rack}{right}{bench}{left}{right2}"""


def _fr_shirt_leather_apron(c):
    o = c["outfit"]; sh = c["outfit_shade"]; lt = c["leather"]; ls = c["leather_shade"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    apron = "M150 520 C160 512 280 512 290 520 L300 640 L140 640 Z"
    return f"""
    <defs><clipPath id="frT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#frT)">
      <path d="M92 500 C88 560 90 600 96 640 M348 500 C352 560 350 600 344 640" stroke="{sh}" stroke-width="3" fill="none"/>
      <path d="M220 470 L220 640" stroke="{sh}" stroke-width="2.5"/>
      {''.join(f'<circle cx="226" cy="{y}" r="3" fill="{sh}"/>' for y in (488, 512))}
      <rect x="104" y="496" width="44" height="44" rx="3" fill="{sh}" opacity="0.55"/><path d="M102 494 L150 494 L148 508 L104 508 Z" fill="{sh}"/>
      <rect x="292" y="496" width="44" height="44" rx="3" fill="{sh}" opacity="0.55"/><path d="M290 494 L338 494 L336 508 L292 508 Z" fill="{sh}"/>
      <rect x="306" y="474" width="7" height="26" rx="2" fill="#F2F0EA" transform="rotate(-6 309 486)"/>
      <rect x="318" y="480" width="4" height="22" rx="1.5" fill="#C9CED4"/>
    </g>
    <path d="M196 450 L220 478 L244 450 L250 456 L222 492 L218 492 L190 456 Z" fill="{sh}"/>
    <path d="M172 446 L196 450 L214 486 L186 478 Z M268 446 L244 450 L226 486 L254 478 Z" fill="{o}" stroke="{sh}" stroke-width="2" stroke-linejoin="round"/>
    <path d="M160 520 C166 490 172 470 180 452 M280 520 C274 490 268 470 260 452" stroke="{ls}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="{apron}" fill="{lt}"/>
    <path d="M150 520 C160 512 280 512 290 520 L291 530 C280 522 160 522 149 530 Z" fill="{ls}"/>
    {''.join(f'<path d="M{x} 534 C{x + 3} 570 {x - 2} 600 {x + 2} 640" stroke="{ls}" stroke-width="1.2" fill="none" opacity="0.6"/>' for x in (176, 214, 252))}
    {''.join(f'<circle cx="{x}" cy="526" r="2.4" fill="#C9CED4"/>' for x in (158, 282))}
    <path d="M170 560 L270 560 M170 560 L172 604 L268 604 L270 560" stroke="{ls}" stroke-width="2" fill="none" stroke-dasharray="3 3"/>
    <g transform="translate(256 548)"><circle r="10" fill="{c["sign"]}" stroke="{a}" stroke-width="1.4"/></g>
    {_larch_cone(256, 550, 0.42, col=a, ink="#F4EEE4")}
    <rect x="300" y="580" width="74" height="30" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="300" y="580" width="74" height="9" rx="4" fill="{c["sign"]}"/><rect x="300" y="585" width="74" height="4" fill="{c["sign"]}"/>
    <text x="337" y="587" font-family="Inter" font-weight="800" font-size="4.4" fill="{a}" text-anchor="middle" letter-spacing="0.6">LARCHMOOR</text>
    <text x="337" y="599" font-family="Inter" font-weight="800" font-size="7.4" fill="#2B3440" text-anchor="middle">FFION</text>
    <text x="337" y="606" font-family="Inter" font-weight="700" font-size="4" fill="#5A6472" text-anchor="middle" letter-spacing="0.4">FABRICATOR</text>"""


def _welding_cap_plait(c):
    h = c["hair"]; hl = c["hair_light"]; cp = c["cap"]; cs = c["cap_shade"]; ac = c["cap_print"]
    # wisps of copper hair at the temples, below the cap
    wisps = (f'<path d="M128 236 C120 262 124 292 132 312 C138 296 140 272 146 246 Z" fill="{h}"/>'
             f'<path d="M312 236 C320 262 316 292 308 312 C302 296 300 272 294 246 Z" fill="{h}"/>'
             f'<path d="M134 250 C130 270 132 288 136 300 M306 250 C310 270 308 288 304 300" stroke="{hl}" stroke-width="2" fill="none" opacity="0.7"/>')
    crown = "M124 250 C114 178 166 134 222 134 C278 134 330 178 316 250 C298 232 266 222 220 222 C174 222 142 232 124 250 Z"
    stars = ''.join(f'<path d="M{x} {y - 4} L{x + 1.2} {y - 1.2} L{x + 4} {y} L{x + 1.2} {y + 1.2} L{x} {y + 4} L{x - 1.2} {y + 1.2} L{x - 4} {y} L{x - 1.2} {y - 1.2} Z" fill="{ac}"/>'
                    for x, y in ((160, 176), (196, 156), (240, 152), (280, 170), (300, 204), (140, 212), (178, 204), (218, 188), (258, 200), (206, 166)))
    cap = (f'<defs><clipPath id="wcC"><path d="{crown}"/></clipPath></defs>'
           f'<path d="{crown}" fill="{cp}"/>'
           f'<g clip-path="url(#wcC)">{stars}<path d="M222 134 L220 222 M170 146 C160 180 158 206 162 228 M274 146 C284 180 286 206 282 228" stroke="{cs}" stroke-width="2" fill="none" opacity="0.8"/></g>'
           # short brim flipped up at the front, showing the lighter underside
           f'<path d="M168 226 C190 214 250 214 272 226 L268 206 C248 196 192 196 172 206 Z" fill="{c["cap_under"]}" stroke="{cs}" stroke-width="2" stroke-linejoin="round"/>'
           f'<path d="M180 212 C200 204 240 204 260 212" stroke="{cs}" stroke-width="1" fill="none" stroke-dasharray="2 2"/>'
           f'<path d="M124 250 C142 232 174 222 220 222 C266 222 298 232 316 250" stroke="{cs}" stroke-width="3" fill="none"/>')
    return wisps + cap


def _welding_cap_plait_back(c):
    h = c["hair"]; hd = c["hair_dark"]; hl = c["hair_light"]
    # thick plait over her right shoulder (viewer's left), ending in a band
    segs = ''
    for i in range(8):
        y = 300 + i * 22
        x = 112 - i * 2
        segs += (f'<ellipse cx="{x - 5}" cy="{y}" rx="13" ry="14" fill="{h}" transform="rotate(-25 {x - 5} {y})"/>'
                 f'<ellipse cx="{x + 7}" cy="{y + 11}" rx="13" ry="14" fill="{hd}" transform="rotate(25 {x + 7} {y + 11})"/>'
                 f'<path d="M{x - 12} {y - 4} Q{x - 4} {y + 4} {x + 2} {y + 8}" stroke="{hl}" stroke-width="2" fill="none" opacity="0.6"/>')
    tail = (f'<rect x="88" y="474" width="26" height="8" rx="3" fill="{c["cap"]}"/>'
            f'<path d="M90 482 C86 498 92 508 100 514 C108 508 116 498 112 482 Z" fill="{h}"/>')
    return f'<path d="M124 260 C112 280 108 296 110 306 L140 312 L138 262 Z" fill="{hd}"/>' + segs + tail


def _kettle_mark(x, y, k=1.0, col="#E8774A", ink="#FFFFFF"):
    # made-up Kettlewick Games emblem: a round kettle whose lid knob is a little candle-wick flame
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M-10 -2 C-12 10 -8 14 0 14 C8 14 12 10 10 -2 C8 -8 -8 -8 -10 -2 Z" fill="{col}" stroke="{ink}" stroke-width="1.2"/>'
            f'<path d="M10 2 L17 -5 L18 -3 L12 6 Z" fill="{col}" stroke="{ink}" stroke-width="1"/>'
            f'<path d="M-10 0 C-17 0 -17 9 -9 9" stroke="{ink}" stroke-width="1.6" fill="none"/>'
            f'<path d="M-7 -5 L7 -5" stroke="{ink}" stroke-width="1.4"/>'
            f'<path d="M0 -6 L0 -9" stroke="{ink}" stroke-width="1"/>'
            f'<path d="M0 -17 C3 -13 3 -10 0 -9 C-3 -10 -3 -13 0 -17 Z" fill="#F7D154"/></g>')


def _tide_cart(x, y, k=1.0, body="#E8774A", wheel="#2E3440"):
    # the made-up game's little delivery cart with a parcel
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<rect x="-10" y="-14" width="10" height="9" fill="#D9B45A" stroke="{wheel}" stroke-width="0.8"/>'
            f'<path d="M-14 -6 L14 -6 L11 4 L-11 4 Z" fill="{body}" stroke="{wheel}" stroke-width="1"/>'
            f'<path d="M14 -6 L20 -12" stroke="{wheel}" stroke-width="1.6" stroke-linecap="round"/>'
            f'<circle cx="-7" cy="6" r="3.6" fill="{wheel}"/><circle cx="7" cy="6" r="3.6" fill="{wheel}"/></g>')


def _indie_game_studio(c):
    a = c["accent"]; t = c["teal"]; o = c["outfit"]
    peg = ''.join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="#000000" opacity="0.07"/>' for x in range(8, 440, 16) for y in range(8, 280, 16))
    wall = (f'<defs><linearGradient id="igW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/>'
            f'<stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs><rect width="{PW}" height="{PH}" fill="url(#igW)"/>{peg}')
    glow = '<circle cx="220" cy="250" r="190" fill="#FFFFFF" opacity="0.22"/>'
    sign = (f'<rect x="140" y="10" width="160" height="50" rx="6" fill="#2B3445"/><rect x="144" y="14" width="152" height="42" rx="4" fill="none" stroke="{a}" stroke-width="0.9"/>'
            + _kettle_mark(166, 38, 0.95, col=a, ink="#F4EEE4")
            + '<text x="234" y="30" font-family="Inter" font-weight="800" font-size="10" fill="#F4EEE4" text-anchor="middle" letter-spacing="1.2">KETTLEWICK</text>'
            f'<text x="234" y="41" font-family="Inter" font-weight="800" font-size="6" fill="{t}" text-anchor="middle" letter-spacing="2">GAMES</text>'
            '<text x="234" y="51" font-family="Inter" font-weight="700" font-size="4.4" fill="#C9D3DE" text-anchor="middle" letter-spacing="0.6">INDIE STUDIO · 3 OF US</text>')
    # milestone board (top left)
    steps = ("PITCH", "GREY-BOX", "ALPHA", "PLAYTEST", "LOCALISE", "STORE PAGE", "LAUNCH")
    rows = ''
    for i, s in enumerate(steps):
        y = 50 + i * 12
        rows += f'<rect x="16" y="{y - 6}" width="7" height="7" rx="1.5" fill="none" stroke="#2E3440" stroke-width="0.8"/>'
        if i < 3:
            rows += f'<path d="M17 {y - 3} L19.5 {y} L24 {y - 8}" stroke="#2E8B57" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
        rows += f'<text x="28" y="{y}" font-family="Inter" font-weight="800" font-size="6" fill="#2E3440">{s}</text>'
    board = ('<rect x="6" y="12" width="114" height="134" rx="3" fill="#8D97A3"/><rect x="10" y="16" width="106" height="126" fill="#FBFBF8"/>'
             '<text x="63" y="28" font-family="Inter" font-weight="800" font-size="6.6" fill="#2B5DA8" text-anchor="middle">TIDECART</text>'
             '<text x="63" y="36" font-family="Inter" font-weight="700" font-size="4.6" fill="#2B5DA8" text-anchor="middle">MILESTONES</text>'
             + rows +
             '<path d="M84 56 Q92 50 100 56 Q108 62 112 56" stroke="#2B7FA8" stroke-width="1.4" fill="none"/>'
             + _tide_cart(96, 74, 0.55, body=a)
             + '<path d="M80 86 L112 86" stroke="#2E3440" stroke-width="1"/>'
             '<path d="M80 94 Q88 90 96 94 Q104 98 112 94" stroke="#2B7FA8" stroke-width="1.2" fill="none"/>'
             '<text x="96" y="108" font-family="Inter" font-weight="700" font-size="3.8" fill="#5D6872" text-anchor="middle">BEAT THE TIDE</text>'
             '<rect x="18" y="138" width="22" height="3" rx="1.5" fill="#2B5DA8"/><rect x="44" y="138" width="22" height="3" rx="1.5" fill="#D9534F"/>')
    def note(x, y, rot, fill, lines):
        out = f'<g transform="rotate({rot} {x + 19} {y + 18})"><rect x="{x}" y="{y}" width="38" height="36" fill="{fill}"/>'
        for i, (tx, col) in enumerate(lines):
            out += f'<text x="{x + 19}" y="{y + 12 + i * 8}" font-family="Inter" font-weight="800" font-size="4.6" fill="{col}" text-anchor="middle">{tx}</text>'
        return out + '</g>'
    notes = (note(126, 76, -5, "#FFF3B0", (("PLAY IT", "#2E3440"), ("YOURSELF", "#B5462E"), ("FIRST", "#2E3440")))
             + note(276, 76, 5, "#BDEBDD", (("PLAYER", "#2E3440"), ("DATA?", "#B5462E"), ("APPROVED", "#2E3440"))))
    # Mei's framed concept print of the causeway (left, lower)
    art = ('<rect x="8" y="158" width="108" height="86" rx="2" fill="#3A3330"/><rect x="13" y="163" width="98" height="64" fill="#F6C98E"/>'
           '<circle cx="90" cy="178" r="8" fill="#FBE3B0"/>'
           '<path d="M13 200 Q38 192 62 200 Q86 208 111 200 L111 227 L13 227 Z" fill="#4E9BB5"/>'
           '<path d="M13 208 L111 204" stroke="#B9A07A" stroke-width="5"/>'
           '<path d="M13 212 Q40 206 62 212 Q86 218 111 212 L111 227 L13 227 Z" fill="#2E7A96" opacity="0.85"/>'
           + _tide_cart(52, 199, 0.42, body=a)
           + '<rect x="13" y="229" width="98" height="11" fill="#F4EEE4"/>'
           '<text x="62" y="237" font-family="Inter" font-weight="800" font-size="4.6" fill="#2E3440" text-anchor="middle">CONCEPT · MEI · NOT AI</text>')
    # monitor on an arm with the grey-box tide test (top right)
    cubes = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="#5A6270" stroke-width="0.6"/>'
                    for x, y, w, h, col in ((340, 80, 18, 22, "#BFC5CD"), (362, 88, 14, 14, "#A9B0BA"), (396, 76, 22, 26, "#C9CED5"), (380, 94, 12, 8, "#9AA2AD")))
    monitor = ('<path d="M430 20 L430 4" stroke="#3A414A" stroke-width="5"/>'
               '<rect x="326" y="18" width="108" height="100" rx="4" fill="#1E242E"/><rect x="331" y="23" width="98" height="84" fill="#7E8895"/>'
               '<rect x="331" y="23" width="98" height="10" fill="#2A3140"/>'
               '<text x="335" y="30.5" font-family="Inter" font-weight="800" font-size="4.6" fill="#E6EBF1">GREY-BOX · TIDE TEST</text>'
               '<rect x="331" y="33" width="98" height="40" fill="#B5D3E3"/>'
               + cubes +
               '<rect x="331" y="96" width="98" height="11" fill="#3F8FB8" opacity="0.85"/>'
               '<path d="M331 96 Q343 92 355 96 Q367 100 379 96 Q391 92 403 96 Q415 100 429 96" stroke="#DDF0FA" stroke-width="1.2" fill="none"/>'
               '<rect x="364" y="80" width="14" height="10" fill="#E8774A" stroke="#2E3440" stroke-width="0.6"/>'
               '<text x="425" y="42" font-family="Inter" font-weight="800" font-size="4" fill="#2E3440" text-anchor="end">THROWAWAY</text>'
               '<rect x="372" y="118" width="16" height="14" fill="#3A414A"/><rect x="356" y="130" width="48" height="5" rx="2" fill="#3A414A"/>')
    # shelf: playtest feedback cards, a toy kettle and a plant (right, lower)
    shelf = ('<rect x="322" y="196" width="118" height="5" fill="#8C6A44"/>'
             '<rect x="330" y="150" width="34" height="46" rx="2" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="0.8"/>'
             '<text x="347" y="160" font-family="Inter" font-weight="800" font-size="4.2" fill="#2E3440" text-anchor="middle">PLAYTEST</text>'
             + ''.join(f'<rect x="334" y="{165 + i * 6}" width="{24 - (i % 2) * 7}" height="1.8" fill="#9AA3AD"/>' for i in range(4))
             + '<text x="347" y="192" font-family="Inter" font-weight="800" font-size="3.6" fill="#B5462E" text-anchor="middle">NO NAMES</text>'
             + _kettle_mark(388, 182, 0.85, col=t, ink="#2E3440")
             + '<path d="M414 196 L418 176 L432 176 L436 196 Z" fill="#C8683E"/>'
             '<path d="M425 176 C418 164 414 158 420 150 M425 176 C428 162 434 156 438 150 M425 176 C424 166 424 160 426 152" stroke="#4E8B5A" stroke-width="3" fill="none" stroke-linecap="round"/>'
             '<rect x="324" y="214" width="112" height="28" rx="3" fill="#2B3445"/>'
             f'<text x="380" y="226" font-family="Inter" font-weight="800" font-size="5" fill="{t}" text-anchor="middle">LQA · FR DE JA PT-BR</text>'
             '<text x="380" y="236" font-family="Inter" font-weight="700" font-size="4.2" fill="#F4EEE4" text-anchor="middle">NATIVE SPEAKERS DECIDE</text>')
    desk = ('<rect x="-10" y="274" width="460" height="14" fill="#9C7A55"/><rect x="-10" y="274" width="460" height="3" fill="#C29C70"/>'
            '<path d="M-10 288 L450 288 L450 640 L-10 640 Z" fill="#6E5640"/>')
    # game controller (left) and a mug (right) on the desk
    pad = ('<path d="M30 256 C20 256 14 270 18 278 C22 284 30 282 36 276 L62 276 C68 282 76 284 80 278 C84 270 78 256 68 256 Z" fill="#2E3440"/>'
           '<circle cx="34" cy="266" r="3" fill="#5A6270"/><circle cx="66" cy="262" r="2.2" fill="#E8774A"/><circle cx="71" cy="267" r="2.2" fill="#3FA9A0"/>'
           '<rect x="44" y="262" width="12" height="3" rx="1.5" fill="#5A6270"/>')
    mug = (f'<rect x="398" y="250" width="22" height="26" rx="4" fill="{o}"/><path d="M420 256 Q429 258 427 265 Q425 271 420 269" stroke="{o}" stroke-width="3.5" fill="none"/>'
           + _kettle_mark(409, 264, 0.42, col="#F4EEE4", ink=c["outfit_shade"]))
    return f"""{wall}{glow}{sign}{board}{notes}{art}{monitor}{shelf}{desk}{pad}{mug}"""


def _camp_collar_wave_shirt(c):
    o = c["outfit"]; sh = c["outfit_shade"]; tee = c["tee"]; t = c["teal"]; a = c["accent"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    waves = ''.join(f'<path d="M{x} {y} q5 -5 10 0 q5 5 10 0" stroke="{c["print"]}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity="0.9"/>'
                    for y in range(478, 650, 26) for x in range(30 + ((y // 26) % 2) * 22, 420, 44))
    return f"""
    <defs><clipPath id="ccT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#ccT)">{waves}
      <path d="M180 446 Q220 474 260 446 L250 640 L190 640 Z" fill="{tee}"/>
      <path d="M92 500 C88 560 90 600 96 640 M348 500 C352 560 350 600 344 640" stroke="{sh}" stroke-width="3" fill="none"/>
    </g>
    <path d="M184 448 Q220 476 256 448" stroke="{tee}" stroke-width="5" fill="none"/>
    <path d="M190 470 L190 640 M250 470 L250 640" stroke="{sh}" stroke-width="2.5"/>
    <path d="M172 446 L146 470 L178 528 L190 472 Z" fill="{o}" stroke="{sh}" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M268 446 L294 470 L262 528 L250 472 Z" fill="{o}" stroke="{sh}" stroke-width="2.4" stroke-linejoin="round"/>
    <path d="M156 470 L176 516 M284 470 L264 516" stroke="{c["print"]}" stroke-width="1.6" opacity="0.7"/>
    {''.join(f'<circle cx="256" cy="{y}" r="3.2" fill="#F4EEE4" stroke="{sh}" stroke-width="1"/>' for y in (548, 590, 632))}
    <path d="M200 452 C206 500 212 540 214 566 M240 452 C234 500 228 540 226 566" stroke="{t}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <rect x="212" y="562" width="16" height="8" rx="2" fill="#9AA3AD"/>
    <rect x="184" y="568" width="72" height="36" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="184" y="568" width="72" height="10" rx="4" fill="#2B3445"/><rect x="184" y="574" width="72" height="4" fill="#2B3445"/>
    <text x="220" y="576" font-family="Inter" font-weight="800" font-size="4.4" fill="{t}" text-anchor="middle" letter-spacing="0.6">KETTLEWICK</text>
    <text x="220" y="590" font-family="Inter" font-weight="800" font-size="8" fill="#2B3440" text-anchor="middle">MALIK</text>
    <text x="220" y="598" font-family="Inter" font-weight="700" font-size="4" fill="#5A6472" text-anchor="middle" letter-spacing="0.4">PROGRAMMER</text>
    <circle cx="128" cy="520" r="11" fill="#F4EEE4" stroke="{sh}" stroke-width="1.5"/>
    {_tide_cart(128, 520, 0.38, body=a)}"""


def _twist_high_top(c):
    h = c["hair"]; hl = c["hair_light"]
    # short twists on a rounded high top, faded sides, crisp lineup at the forehead
    fade = (f'<path d="M134 286 C130 262 132 238 140 216 L152 214 C146 240 144 264 144 290 C140 290 136 289 134 286 Z" fill="{h}" opacity="0.8"/>'
            f'<path d="M306 286 C310 262 308 238 300 216 L288 214 C294 240 296 264 296 290 C300 290 304 289 306 286 Z" fill="{h}" opacity="0.8"/>')
    tp = "M140 224 C136 170 150 126 176 116 C200 108 240 108 264 116 C290 126 304 170 300 224 C290 216 270 212 220 212 C170 212 150 216 140 224 Z"
    top = f'<defs><clipPath id="thT"><path d="{tp}"/></clipPath></defs><path d="{tp}" fill="{h}"/>'
    twists = ''
    for row, y0 in enumerate((122, 146, 170, 192)):
        for x in range(150 + (row % 2) * 9, 296, 18):
            if (x - 220) ** 2 / (80 ** 2) + (y0 - 160) ** 2 / (70 ** 2) > 1.25:
                continue
            twists += (f'<path d="M{x} {y0 + 18} q-3 -4 0 -7 q3 -4 0 -8 q-2 -3 0 -5" stroke="{hl}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="0.85"/>')
    line = f'<path d="M150 216 L162 212 C190 208 250 208 278 212 L290 216" stroke="{h}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    return fade + top + f'<g clip-path="url(#thT)">{twists}</g>' + line


def _penny_mark(x, y, k=1.0, col="#D9A441", ink="#24453A"):
    # made-up Pennyfold emblem: a round coin with its top-right corner folded down like a page
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<path d="M0 -12 A12 12 0 1 0 12 0 L4 0 L4 -8 Z" fill="{col}" stroke="{ink}" stroke-width="1.2" stroke-linejoin="round"/>'
            f'<path d="M4 -8 L4 0 L12 0 Z" fill="#F4EEE4" stroke="{ink}" stroke-width="1" stroke-linejoin="round"/>'
            f'<path d="M0 -12 L4 -8" stroke="{ink}" stroke-width="1"/>'
            f'<circle cx="-2" cy="2" r="5.5" fill="none" stroke="{ink}" stroke-width="0.9" opacity="0.6"/></g>')


def _broker_office(c):
    a = c["accent"]; g = c["sign"]; o = c["outfit"]
    wall = (f'<defs><linearGradient id="brW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["wall_top"]}"/>'
            f'<stop offset="1" stop-color="{c["wall_bot"]}"/></linearGradient></defs><rect width="{PW}" height="{PH}" fill="url(#brW)"/>'
            + ''.join(f'<rect x="0" y="{y}" width="{PW}" height="1" fill="#000000" opacity="0.035"/>' for y in range(14, 280, 22)))
    glow = '<circle cx="220" cy="250" r="190" fill="#FFFFFF" opacity="0.2"/>'
    sign = (f'<rect x="138" y="10" width="164" height="50" rx="6" fill="{g}"/><rect x="142" y="14" width="156" height="42" rx="4" fill="none" stroke="{a}" stroke-width="0.9"/>'
            + _penny_mark(164, 37, 1.0, col=a, ink="#F4EEE4")
            + '<text x="236" y="30" font-family="Inter" font-weight="800" font-size="10.5" fill="#F4EEE4" text-anchor="middle" letter-spacing="1.4">PENNYFOLD</text>'
            f'<text x="236" y="41" font-family="Inter" font-weight="800" font-size="5.6" fill="{a}" text-anchor="middle" letter-spacing="1.6">INSURANCE BROKERS</text>'
            '<text x="236" y="51" font-family="Inter" font-weight="700" font-size="4.4" fill="#CFE0D8" text-anchor="middle" letter-spacing="0.6">BUSINESS · HOME · PROPERTY</text>')
    # client file board with coloured divider tabs (top left)
    tabs = (("ENQUIRY", "#D9534F"), ("FACT-FIND", "#E8A23A"), ("WORDING", "#E9D35B"), ("RENEWAL", "#5DAE6B"),
            ("CLAIM", "#3F8FB8"), ("CARE", "#7A6BC2"), ("LEARNING", "#C2669A"))
    rows = ''
    for i, (s, col) in enumerate(tabs):
        y = 50 + i * 12
        rows += f'<rect x="14" y="{y - 7}" width="9" height="8" rx="1.5" fill="{col}"/>'
        rows += f'<text x="18.5" y="{y - 1.2}" font-family="Inter" font-weight="800" font-size="4.6" fill="#FFFFFF" text-anchor="middle">{i + 1}</text>'
        rows += f'<text x="28" y="{y}" font-family="Inter" font-weight="800" font-size="6" fill="#2E3440">{s}</text>'
        if i < 3:
            rows += f'<path d="M80 {y - 3} L82.5 {y} L87 {y - 8}" stroke="#2E8B57" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    board = ('<rect x="6" y="12" width="114" height="134" rx="3" fill="#8D97A3"/><rect x="10" y="16" width="106" height="126" fill="#FBFBF8"/>'
             '<text x="63" y="28" font-family="Inter" font-weight="800" font-size="6.4" fill="#24453A" text-anchor="middle">CLIENT FILE</text>'
             '<text x="63" y="36" font-family="Inter" font-weight="700" font-size="4.4" fill="#24453A" text-anchor="middle">ESTHER · GROOMING SALON</text>'
             + rows +
             '<path d="M92 54 L110 54 L110 66 L92 66 Z" fill="none" stroke="#5D6872" stroke-width="0.8"/>'
             '<path d="M92 54 L101 48 L110 54" fill="none" stroke="#5D6872" stroke-width="0.8"/>'
             '<path d="M97 66 L97 60 L105 60 L105 66" fill="none" stroke="#5D6872" stroke-width="0.8"/>'
             '<text x="101" y="74" font-family="Inter" font-weight="700" font-size="3.4" fill="#5D6872" text-anchor="middle">SALON 2</text>'
             '<rect x="18" y="136" width="22" height="3" rx="1.5" fill="#24453A"/><rect x="44" y="136" width="22" height="3" rx="1.5" fill="#D9534F"/>')
    def note(x, y, rot, fill, lines):
        out = f'<g transform="rotate({rot} {x + 19} {y + 18})"><rect x="{x}" y="{y}" width="38" height="36" fill="{fill}"/>'
        for i, (tx, col) in enumerate(lines):
            out += f'<text x="{x + 19}" y="{y + 12 + i * 8}" font-family="Inter" font-weight="800" font-size="4.6" fill="{col}" text-anchor="middle">{tx}</text>'
        return out + '</g>'
    notes = (note(126, 76, -5, "#FFF3B0", (("THE", "#2E3440"), ("WORDING", "#B5462E"), ("WINS", "#2E3440")))
             + note(276, 76, 5, "#CFE6F7", (("ADVICE?", "#B5462E"), ("LICENSED", "#2E3440"), ("PEOPLE", "#2E3440"))))
    # shelf of policy wording binders (left, lower)
    spines = (("PROPERTY", "#3F6E8C"), ("LIABILITY", "#8C4A3F"), ("BUSINESS INT.", "#4F7A55"), ("HOME", "#7A6440"), ("FLEET", "#4A4F6E"))
    bind = ''
    for i, (lbl, col) in enumerate(spines):
        x = 14 + i * 20
        bind += (f'<rect x="{x}" y="170" width="18" height="70" rx="1.5" fill="{col}"/>'
                 f'<rect x="{x + 3}" y="178" width="12" height="44" rx="1" fill="#F4EEE4"/>'
                 f'<text transform="translate({x + 11} 200) rotate(-90)" font-family="Inter" font-weight="800" font-size="4" fill="#2E3440" text-anchor="middle">{lbl}</text>'
                 f'<circle cx="{x + 9}" cy="230" r="2.6" fill="none" stroke="#F4EEE4" stroke-width="1"/>')
    shelf_l = ('<rect x="8" y="154" width="108" height="12" rx="2" fill="#24453A"/>'
               '<text x="62" y="162.5" font-family="Inter" font-weight="800" font-size="5" fill="#F4EEE4" text-anchor="middle" letter-spacing="0.8">POLICY WORDINGS</text>'
               + bind + '<rect x="6" y="240" width="112" height="5" fill="#8C6A44"/>')
    # rainy window with an umbrella on a hook (top right)
    rain = ''.join(f'<path d="M{x} {y} l-3 9" stroke="#E6EEF4" stroke-width="1" opacity="0.8"/>' for x, y in
                   ((342, 30), (360, 46), (378, 28), (396, 52), (414, 34), (350, 70), (370, 86), (390, 70), (408, 90), (424, 62), (340, 98), (418, 104)))
    window = ('<rect x="326" y="16" width="108" height="104" rx="3" fill="#E8E2D6"/><rect x="332" y="22" width="96" height="92" fill="#8FA4B5"/>'
              '<path d="M332 84 L346 72 L358 80 L372 66 L388 78 L402 68 L428 82 L428 114 L332 114 Z" fill="#6E8396"/>'
              '<rect x="338" y="88" width="16" height="26" fill="#5E7183"/><rect x="392" y="84" width="20" height="30" fill="#5E7183"/>'
              + rain +
              '<rect x="378" y="22" width="4" height="92" fill="#E8E2D6"/><rect x="332" y="66" width="96" height="4" fill="#E8E2D6"/>'
              '<rect x="322" y="118" width="116" height="6" rx="2" fill="#D8D0C2"/>')
    umbrella = ('<circle cx="320" cy="130" r="2.4" fill="#5A6270"/>'
                '<path d="M316 140 Q316 131 320 131 Q325 131 325 136" stroke="#8C6A44" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
                '<path d="M316 140 L316 152" stroke="#5A6270" stroke-width="1.6"/>'
                f'<path d="M310 152 Q316 148 322 152 L318 202 L314 202 Z" fill="{g}"/>'
                '<path d="M316 152 L316 202 M312.5 156 L315 200 M319.5 156 L317 200" stroke="#1B342C" stroke-width="0.8"/>'
                '<path d="M309 160 L323 160" stroke="#F4EEE4" stroke-width="1.6" opacity="0.8"/>'
                '<path d="M316 202 L316 210" stroke="#5A6270" stroke-width="1.6" stroke-linecap="round"/>')
    # renewals tray and approved-tools panel (right, lower)
    tray = ('<rect x="334" y="148" width="98" height="6" rx="1" fill="#8C6A44"/>'
            + ''.join(f'<rect x="{338 + i * 3}" y="{156 + i * 4}" width="86" height="20" rx="1" fill="{col}" stroke="#9A8A6A" stroke-width="0.6"/>'
                      for i, col in enumerate(("#E9D7A8", "#F1E3BC", "#E4CF97")))
            + '<rect x="334" y="176" width="98" height="20" rx="2" fill="#3A414A"/>'
            '<text x="383" y="189" font-family="Inter" font-weight="800" font-size="5.4" fill="#F4EEE4" text-anchor="middle" letter-spacing="0.8">RENEWALS · DEC</text>'
            '<rect x="324" y="210" width="112" height="32" rx="3" fill="#FFFFFF" stroke="#B9C2CC" stroke-width="0.8"/>'
            f'<rect x="324" y="210" width="112" height="9" rx="3" fill="{g}"/><rect x="324" y="215" width="112" height="4" fill="{g}"/>'
            '<text x="380" y="217" font-family="Inter" font-weight="800" font-size="4.4" fill="#F4EEE4" text-anchor="middle" letter-spacing="0.6">CLIENT DATA</text>'
            '<text x="380" y="228" font-family="Inter" font-weight="800" font-size="5" fill="#2E3440" text-anchor="middle">APPROVED TOOLS ONLY</text>'
            '<text x="380" y="237" font-family="Inter" font-weight="700" font-size="4" fill="#B5462E" text-anchor="middle">NO FREE APPS · NO COPY-PASTE</text>')
    desk = ('<rect x="-10" y="274" width="460" height="14" fill="#7E5E44"/><rect x="-10" y="274" width="460" height="3" fill="#A88262"/>'
            '<path d="M-10 288 L450 288 L450 640 L-10 640 Z" fill="#5E4634"/>')
    folder = ('<path d="M14 262 L86 262 L90 276 L10 276 Z" fill="#D9B877"/>'
              '<rect x="14" y="250" width="70" height="14" rx="1" fill="#E8CE90"/>'
              + ''.join(f'<rect x="{18 + i * 9}" y="245" width="7" height="6" rx="1" fill="{col}"/>' for i, (_, col) in enumerate(tabs))
              + '<text x="49" y="260" font-family="Inter" font-weight="800" font-size="4.6" fill="#4A3A20" text-anchor="middle">ESTHER · SALON</text>')
    mug = (f'<rect x="398" y="250" width="22" height="26" rx="4" fill="{g}"/><path d="M420 256 Q429 258 427 265 Q425 271 420 269" stroke="{g}" stroke-width="3.5" fill="none"/>'
           + _penny_mark(409, 264, 0.42, col=a, ink="#F4EEE4"))
    return f"""{wall}{glow}{sign}{board}{notes}{shelf_l}{window}{umbrella}{tray}{desk}{folder}{mug}"""


def _quarter_zip_oxford(c):
    o = c["outfit"]; sh = c["outfit_shade"]; s = c["shirt"]; a = c["accent"]; g = c["sign"]
    torso = "M34 640 C34 522 88 464 172 446 Q220 466 268 446 C352 464 406 522 406 640 Z"
    rib = ''.join(f'<path d="M{x} 600 L{x} 640" stroke="{sh}" stroke-width="1.4" opacity="0.6"/>' for x in range(40, 404, 7))
    knit = ''.join(f'<path d="M{x} 470 L{x} 640" stroke="{sh}" stroke-width="0.8" opacity="0.25"/>' for x in range(46, 400, 9))
    return f"""
    <defs><clipPath id="qzT"><path d="{torso}"/></clipPath></defs>
    <rect x="190" y="372" width="60" height="90" rx="22" fill="{c["skin_shade"]}"/>
    <path d="{torso}" fill="{o}"/>
    <g clip-path="url(#qzT)">{knit}{rib}
      <path d="M92 500 C88 560 90 600 96 640 M348 500 C352 560 350 600 344 640" stroke="{sh}" stroke-width="3" fill="none"/>
    </g>
    <path d="M194 450 L220 520 L246 450 Z" fill="{s}"/>
    <path d="M200 450 L220 492 L240 450" fill="none" stroke="#9FB3C8" stroke-width="1.2"/>
    <path d="M186 440 L220 478 L204 492 L176 454 Z M254 440 L220 478 L236 492 L264 454 Z" fill="{s}" stroke="#9FB3C8" stroke-width="1.2" stroke-linejoin="round"/>
    <circle cx="220" cy="486" r="1.8" fill="#FFFFFF" stroke="#9FB3C8" stroke-width="0.6"/>
    <path d="M168 442 C176 470 196 500 216 524 L216 530 L206 530 C186 506 166 480 156 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M272 442 C264 470 244 500 224 524 L224 530 L234 530 C254 506 274 480 284 452 Z" fill="{o}" stroke="{sh}" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M220 524 L220 640" stroke="{sh}" stroke-width="3"/>
    <path d="M220 524 L220 640" stroke="#C9CED4" stroke-width="1.2" stroke-dasharray="1.6 1.6"/>
    <rect x="216" y="524" width="8" height="14" rx="2" fill="#C9CED4" stroke="#7E8792" stroke-width="0.8"/>
    <path d="M186 474 C190 520 196 556 198 578 M254 474 C250 520 244 556 242 578" stroke="{g}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <rect x="190" y="574" width="16" height="8" rx="2" fill="#9AA3AD"/>
    <rect x="160" y="580" width="76" height="38" rx="4" fill="#FFFFFF" stroke="#9AA6B2" stroke-width="1"/>
    <rect x="160" y="580" width="76" height="10" rx="4" fill="{g}"/><rect x="160" y="586" width="76" height="4" fill="{g}"/>
    <text x="198" y="588" font-family="Inter" font-weight="800" font-size="4.4" fill="{a}" text-anchor="middle" letter-spacing="0.6">PENNYFOLD</text>
    <text x="198" y="603" font-family="Inter" font-weight="800" font-size="8" fill="#2B3440" text-anchor="middle">HAMISH</text>
    <text x="198" y="611" font-family="Inter" font-weight="700" font-size="3.8" fill="#5A6472" text-anchor="middle" letter-spacing="0.3">ACCOUNT EXECUTIVE</text>
    <circle cx="306" cy="528" r="11" fill="#F4EEE4" stroke="{sh}" stroke-width="1.5"/>
    {_penny_mark(306, 529, 0.6, col=a, ink=g)}"""


def _side_part_grey_temples(c):
    h = c["hair"]; hl = c["hair_light"]; gr = c["hair_grey"]
    # neat side part on his right (viewer's left), combed across, short sideburns with grey at the temples
    side_l = f'<path d="M132 276 C128 256 130 236 138 216 L150 214 C144 234 142 254 142 276 Z" fill="{h}"/>'
    side_r = f'<path d="M308 276 C312 256 310 236 302 216 L290 214 C296 234 298 254 298 276 Z" fill="{h}"/>'
    grey = (f'<path d="M133 270 C130 254 132 238 138 224 L143 224 C139 240 138 256 139 270 Z" fill="{gr}" opacity="0.9"/>'
            f'<path d="M307 270 C310 254 308 238 302 224 L297 224 C301 240 302 256 301 270 Z" fill="{gr}" opacity="0.9"/>')
    tp = "M138 232 C132 178 150 132 190 118 C226 106 268 112 292 134 C308 152 312 196 302 232 C296 220 286 210 272 204 C248 196 214 196 194 202 C178 206 164 214 152 222 C146 226 142 229 138 232 Z"
    top = f'<defs><clipPath id="spT"><path d="{tp}"/></clipPath></defs><path d="{tp}" fill="{h}"/>'
    strands = ''.join(f'<path d="M{176 + i * 2} {206 - i * 11} C{214} {184 - i * 11} {262} {190 - i * 9} {300} {222 - i * 6}" stroke="{hl}" stroke-width="2.2" fill="none" opacity="0.8"/>'
                      for i in range(1, 8))
    left = ''.join(f'<path d="M{180 - i * 2} {200 - i * 14} C{164} {200 - i * 10} {150} {212 - i * 6} {140} {230 - i * 4}" stroke="{hl}" stroke-width="2" fill="none" opacity="0.6"/>'
                   for i in range(1, 6))
    part = '<path d="M180 204 C174 176 176 146 186 120" stroke="#F0D9C0" stroke-width="1.6" fill="none" opacity="0.4"/>'
    return side_l + side_r + grey + top + f'<g clip-path="url(#spT)">{strands}{left}</g>' + part

class Presenter:
    def __init__(self, cfg=STUDENT):
        self.bg = _render(backdrop(cfg)).convert("RGB")
        self.body = _render(body(cfg))
        self.heads = {(m, b): _render(head(cfg, m, b)) for m in range(5) for b in (0, 1)}
        self.cache = {}
    def frame(self, mouth, blink, dy):
        k = (mouth, blink, dy)
        if k not in self.cache:
            im = self.bg.copy()
            im.paste(self.body, (0, max(0, dy // 2)), self.body)
            h = self.heads[(mouth, blink)]
            im.paste(h, (0, dy), h)
            self.cache[k] = np.asarray(im, dtype=np.float32)
        return self.cache[k]

if __name__ == "__main__":
    import sys
    p = Presenter(PRESENTERS[sys.argv[1]])
    sheet = Image.new("RGB", (PW * 5, PH))
    for i, (m, b) in enumerate([(0, 0), (1, 0), (2, 0), (3, 0), (4, 1)]):
        sheet.paste(Image.fromarray(p.frame(m, b, 0).astype(np.uint8)), (i * PW, 0))
    import os; d = os.path.expanduser("~/work"); os.makedirs(d, exist_ok=True); sheet.save(d + "/character_sheet_" + sys.argv[1] + ".png"); print(d + "/character_sheet_" + sys.argv[1] + ".png")
