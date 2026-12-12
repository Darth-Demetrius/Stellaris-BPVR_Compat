My fix for [url=https://steamcommunity.com/sharedfiles/filedetails/?id=3576949303]BPVR Compatibility Patch[/url].

This mod adds compatibility for [url=https://steamcommunity.com/sharedfiles/filedetails/?id=1732447147]Planetary Diversity - More Arcologies[/url], and fixes weird syntax in a number of places.

I have not extensively tested this, so it's possible there are uncaught bugs. I have the code on [url=https://github.com/Darth-Demetrius/Stellaris-BPVR_Compat]my github[/url], so if I push an update that breaks something you can download an older version. This is up-to-date with BPVR as of Sep 16 2026.

Changes:[list]
 [*] Compatibility for Planetary Diversity More Arcologies:[list]
  [*] New file: pd_arcology_districts_1732447147.txt
  [*] New file: �������_pd_overwrite_districts_1732447147.txt - added compat to vop_overwrite's district_city
  [*] New file: ��������_ag_overwrite_districts_1732447147.txt - same as above, with additional compat for ag

  [*] New file: 04_secondary_zones_pd_1732447147.txt[/list]

 [*] Syntax fixes to BPVR Compatibility files:[list]
  [*] !!!!!!!!_00_KZ_VOY_terran_relic_districts_2766998502.txt Lines 14, 18: removed "?"
  [*] !!!!!!!!_03_KZ_VOY_battlestar_districts_2766998502.txt Line 12: removed "?"
  [*] 07_ark_districts_EaC_1100284147.txt Line 40: removed "?"

  [*] ethic_rebuild_arkship_zones_1100284147.txt Lines 9, 18, 25, 83, 204, 213, 220, 479, 486, 494, 501, 572, 579, 587, 594: Removed "?"
  [*] giga_zones_1121692237.txt Lines 147, 183, 225, 295, 362, 421, 486, 543, 610 Removed "?"
  [*] xhk_worldark_zones_3758686268.txt Lines 1120, 1126 Removed "?"[/list]
[/list]
