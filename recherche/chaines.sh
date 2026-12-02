# Blocs de la chaîne de recherche retenue le 2026-11-08 (V2), syntaxe OpenAlex.
# Usage : . recherche/chaines.sh ; python3 recherche/openalex.py "($S1) OR ($S2)" --depuis 1900
WEB='(web OR website OR websites OR "web page" OR "web pages" OR "web application" OR "web applications" OR "web apps" OR "web interface" OR "web interfaces" OR "web UI" OR "web-based")'
ACC='(accessibility OR a11y OR WCAG OR "keyboard users" OR "keyboard navigation")'
USR='(keyboard OR "screen reader" OR "screen readers" OR "assistive technology" OR "assistive technologies")'
AUT='(detect OR detecting OR detection OR "automated testing" OR "automatically detect" OR crawler OR crawling OR exploration OR "model-based" OR simulating OR simulation)'
DEF='("accessibility issues" OR "accessibility failures" OR "accessibility barriers" OR "accessibility testing" OR "accessibility evaluation" OR "accessibility problems" OR "accessibility violations")'
DYN='(crawler OR crawling OR crawl OR exploration OR "dynamic analysis" OR "dynamic content" OR "dynamic web" OR runtime OR "single page" OR "single-page" OR "website states" OR "application states" OR "UI states" OR "user interaction" OR "user interactions" OR agent OR agents OR "model-based" OR "navigation model")'
S1="$ACC AND $USR AND $AUT AND $WEB"
S2="$DEF AND $DYN AND $WEB"
