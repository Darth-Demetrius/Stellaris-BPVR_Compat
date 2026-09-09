My fix for [url=https://steamcommunity.com/sharedfiles/filedetails/?id=3576949303]BPVR Compatibility Patch[/url].

This mod adds compatibility for [url=https://steamcommunity.com/sharedfiles/filedetails/?id=1732447147]Planetary Diversity - More Arcologies[/url] continued from my other mod: [url=https://steamcommunity.com/sharedfiles/filedetails/?id=3612921577]BPVR - PD Arcologies Patch[/url]. And fixes wierd syntax in a number of places.

I have not extensively tested this, so it's possible there are uncaught bugs. I have the code on [url=https://github.com/Darth-Demetrius/Stellaris-BPVR_Compat]my github[/url], so if I push an update that breaks something you can download an older version. This is up-to-date with BPVR as of Sep 8 2026.

Changes:[list]
 [*] Compatibility for Planetary Diversity More Arcologies:[list]
  [*] New file: pd_arcology_districts_1732447147.txt
  [*] New file: �������_pd_overwrite_districts_1732447147.txt - added compat to vop_overwrite's district_city
  [*] New file: ��������_ag_overwrite_districts_1732447147.txt - same as above, with additional compat for ag

  [*] New file: 04_secondary_zones_pd_1732447147.txt[/list]

 [*] Syntax fixes to BPVR Compatibility files:[list]
  [*] !!!!!!!!_00_KZ_VOY_terran_relic_districts_2766998502.txt Lines 14, 18: removed "?"
  [*] !!!!!!!!_03_KZ_VOY_battlestar_districts_2766998502.txt Line 12: removed "?"
  [*] 07_ark_districts_EaC_1100284147.txt Line 39: removed "?"
  [*] sm_theta_districts_2820330517.txt Line 68: added "owner = " scope
  [*] ������_vop_overwrite_districts_3387068412.txt Lines 26, 248, 472: removed "?"

  [*] ethic_rebuild_arkship_zones_1100284147.txt Lines 9, 18, 20, 67, 187, 196, 198, 423, 425, 433, 435, 506, 508, 516, 518: Removed "?"
  [*] giga_zones_1121692237.txt Lines 147, 221, 295, 362, 421, 486, 543, 610 Removed "?"
  [*] xhk_worldark_zones_3758686268.txt Lines 1027, 1033 Removed "?"[/list]
[/list]
