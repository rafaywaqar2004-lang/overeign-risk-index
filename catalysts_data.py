"""
UPCOMING_CATALYSTS: a small, deliberately incomplete calendar of concrete,
dated, sourced forward-looking events -- scheduled elections, IMF program
review windows, and similar institutional milestones -- for the countries
where one is actually confirmed in a reliable, checkable source.

This is NOT a forecast and NOT an attempt at full 34-country coverage. Two
disciplines, both inherited from this project's existing "never silently
fill a gap" principle (see the driver_data.py radar chart's amber "not
reported" markers):

1. Every entry needs a real, checkable date and source -- either drawn
   directly from this repo's own already-sourced CURRENT_GOVERNMENT /
   FINANCING_ARRANGEMENTS entries in context_data.py, or freshly verified
   against an official/primary source (an IMF press release or program
   document, a national election authority, a major wire service) as of
   this module's last review date below.
2. A country with no confirmed dated catalyst gets nothing here -- the app
   shows an explicit "no confirmed near-term catalyst identified" message
   for it, rather than a manufactured placeholder. Silence here means
   "nothing verified," not "nothing happening."

Each entry: {
    'date': ISO 'YYYY-MM-DD' where a specific date is confirmed, otherwise
            a plain-language window ('2026 Q4', 'By mid-2028') -- never a
            guessed exact date where the source itself only gives a window,
    'category': one of Election / IMF Review / Program Milestone / Political Transition,
    'event': short title,
    'detail': 1-3 sentences of real, sourced context -- what's confirmed vs.
              still unconfirmed (e.g. mission timing "to be announced"),
    'sources': [(label, url), ...],
}
"""

LAST_REVIEWED = "2027-01-01"

UPCOMING_CATALYSTS = {
    'MAR': [{
        'date': '2026-09-23',
        'category': 'Election',
        'event': 'General/legislative elections -- held, results confirmed',
        'detail': (
            "Morocco held its general election as scheduled on September 23, 2026. The centrist "
            "Authenticity and Modernity Party (PAM), led by Fouzi Lekjaa, won the most seats (97), "
            "followed by outgoing PM Aziz Akhannouch's RNI (66, down sharply from 102 in 2021), "
            "Istiqlal (65), and a resurgent PJD under Abdelilah Benkirane (54). Akhannouch, who had "
            "already stepped down as RNI leader, did not stand for re-election, confirming the "
            "leadership change flagged ahead of the vote. Turnout fell to 38% -- the lowest since "
            "2007. Government formation talks were underway as of this review; King Mohammed VI's "
            "position as head of state is unaffected."
        ),
        'sources': [
            ('Wikipedia — 2026 Moroccan general election', 'https://en.wikipedia.org/wiki/2026_Moroccan_general_election'),
            ('Atalayar — PAM wins Morocco\'s legislative elections with 97 seats as voter abstention climbs to 62%', 'https://www.atalayar.com/en/articulo/politics/pam-wins-moroccos-legislative-elections-with-97-seats-voter-abstention-climbs-to-62/20260924101429229488.html'),
            ('Morocco World News — Morocco\'s 2026 Legislative Turnout Falls to 38%, Below the 2021 Level', 'https://www.moroccoworldnews.com/2026/09/339545/moroccos-2026-legislative-turnout-falls-to-38-below-the-2021-level/'),
        ],
    }],
    'ISR': [{
        'date': '2026-10-27',
        'category': 'Election',
        'event': 'General election -- held; Netanyahu lost his governing majority',
        'detail': (
            "Israel's election was held as scheduled on October 27, 2026. Netanyahu's Likud-led "
            "bloc won 53 seats -- short of the 61 needed for a majority -- while the opposition and "
            "Arab parties together reached roughly 65. Per Wikipedia and CNN reporting, Gadi Eisenkot "
            "was given the mandate to form a government, which passed a Knesset confidence vote on "
            "December 10, 2026, ending Netanyahu's premiership and returning his bloc to opposition. "
            "Some secondary details in the available sources were inconsistent, so this should be "
            "treated as the best-available account rather than fully reconciled against primary "
            "Knesset records."
        ),
        'sources': [
            ("Haaretz — Netanyahu Coalition Announces Israel's 2026 Election Will Take Place on October 27", 'https://www.haaretz.com/israel-news/elections/2026-07-12/ty-article/.premium/israels-2026-election-will-take-place-on-october-27-netanyahu-coalition-says/0000019f-56aa-d9b4-abdf-dfebadd60000'),
            ('CNN — The final Israeli election results are in. Netanyahu hasn\'t won', 'https://www.cnn.com/2026/10/28/middleeast/netanyahu-israel-election-intl'),
            ('Wikipedia — 2026 Israeli legislative election', 'https://en.wikipedia.org/wiki/2026_Israeli_legislative_election'),
        ],
    }],
    'SSD': [{
        'date': '2027-02-11 (postponed again from 2026-12-22)',
        'category': 'Election',
        'event': 'First general election since independence -- postponed a sixth time',
        'detail': (
            "South Sudan's National Elections Commission postponed the vote a sixth time, moving it "
            "from December 22, 2026 to February 11, 2027 (decision reported November 14, 2026); a "
            "45-day campaign period is set to run December 27, 2026 to February 9, 2027. Voter "
            "registration passed 2.86 million by December 1, 2026 but was still underway. Riek "
            "Machar's opposition faction reportedly rejects the vote while a rival, Juba-based wing "
            "of his own party supports it -- continuing the elite instability flagged in prior "
            "reviews, now compounded by a split within the opposition itself over whether to "
            "participate at all."
        ),
        'sources': [
            ('Wikipedia — 2026 South Sudanese general election', 'https://en.wikipedia.org/wiki/2026_South_Sudanese_general_election'),
            ('Wikipedia — 2026 in South Sudan', 'https://en.wikipedia.org/wiki/2026_in_South_Sudan'),
            ('Rio Times — South Sudan Voter Count Reaches 2.86 Million', 'https://www.riotimesonline.com/south-sudan-voter-registration-2-86-million-nec/'),
        ],
    }],
    'EGY': [{
        'date': '2026-11-18 (staff-level deal) / Dec 2026 (Board approval reported)',
        'category': 'IMF Review',
        'event': "EFF/RSF arrangement's eighth/final review -- completed, program concluded",
        'detail': (
            "Egypt's Extended Fund Facility reached its scheduled conclusion. The IMF and Egypt "
            "reached a staff-level agreement on the eighth and final EFF review plus the third RSF "
            "review on November 18, 2026, and reporting from late November/December 2026 describes "
            "IMF Executive Board approval unlocking roughly $2.3bn (about $1.5bn under the EFF, "
            "$800m under the RSF) -- taking both arrangements to their full agreed size (SDR 6,111.69m "
            "EFF / SDR 1,000m RSF per some outlets). At a December 10 briefing, IMF spokesperson Julie "
            "Kozack said whether Egypt seeks a successor program is for Cairo to decide; no new "
            "program had been announced as of this review. Available sources did not give an exact "
            "Board approval date, so that detail should be verified against an IMF press release if "
            "precision is needed."
        ),
        'sources': [
            ('IMF — Executive Board Completes the Fifth and Sixth Reviews (Feb 26, 2026)', 'https://www.imf.org/en/news/articles/2026/02/26/pr-26064-egypt-imf-completes-5th-and-6th-revs-under-ext-arrange-under-eff-and-1st-rev-under-rsa'),
            ('IMF — Executive Board Completes the Seventh Review (Jul 30, 2026)', 'https://www.imf.org/en/news/articles/2026/07/30/pr26271-egypt-imf-completes-the-7th-review-under-eff-and-2nd-review-under-the-rsf'),
            ('Forbes Middle East — Egypt Secures $2.3B As It Completes Final IMF Reviews', 'https://www.forbesmiddleeast.com/industry/economy/egypt-unlocks-$23b-as-imf-completes-final-loan-reviews'),
            ('Mirage News — IMF Reaches Staff-Level Deal on Egypt\'s Eighth Review', 'https://www.miragenews.com/imf-reaches-staff-level-deal-on-egypts-eighth-1779745/'),
        ],
    }],
    'JOR': [{
        'date': '2026 Q4 (on or after Nov 1, 2026)',
        'category': 'IMF Review',
        'event': 'Sixth EFF/RSF review',
        'detail': (
            "Jordan's own IMF program design document sets the sixth review of the Extended Fund "
            "Facility/Resilience and Sustainability Facility arrangement as expected 'on or after "
            "November 1, 2026' (the fifth review, targeted for 'on or after May 1, 2026,' was actually "
            "completed June 17, 2026 -- program reviews have run slightly behind their own schedule)."
        ),
        'sources': [
            ('IMF eLibrary — Jordan program document (fifth/sixth review timing)', 'https://www.elibrary.imf.org/downloadpdf/view/journals/002/2025/338/002.2025.issue-338-en.pdf'),
            ('IMF — Executive Board Completes Fifth Review (Jun 17, 2026)', 'https://www.imf.org/en/news/articles/2026/06/17/pr26211-jordan-imf-completes-5th-review-under-eff-and-2nd-review-under-rsf-arrangements'),
        ],
    }],
    'PAK': [{
        'date': '2026-12-11',
        'category': 'IMF Review',
        'event': 'Fourth EFF review / third RSF review -- completed, Board approved $1.2bn',
        'detail': (
            "The IMF mission that visited Pakistan September 23-October 7, 2026 led to a staff-level "
            "agreement (announced October 8), and the IMF Executive Board approved the fourth EFF "
            "review and third RSF review on December 11, 2026, disbursing about $1.2bn (~$1bn under "
            "the EFF, ~$205m under the RSF) and bringing total program disbursements to roughly $6bn. "
            "The Board also concluded the 2026 Article IV consultation and approved a waiver for "
            "non-observance of the end-June 2026 performance criterion on new tax returns. Both the "
            "37-month, $7bn EFF and the 28-month, $1.4bn RSF are scheduled to conclude by September "
            "2027."
        ),
        'sources': [
            ('Dawn — IMF\'s Executive Board approves $1.2 billion financing for Pakistan\'s reform programme', 'https://www.dawn.com/news/1998725'),
            ('Geo News — Pakistan secures $1.2bn IMF funding as executive board clears two loan reviews', 'https://www.geo.tv/latest/694775-pakistan-secures-12bn-imf-funding-as-executive-board-clears-two-loan-reviews'),
            ('ProPakistani — IMF reaches staff-level agreement with Pakistan on 4th EFF review, unlocking $1.2 billion loan', 'https://propakistani.pk/2026/10/08/imf-reaches-staff-level-agreement-with-pakistan-on-4th-eff-review-unlocking-1-2-billion-loan/'),
        ],
    }],
    'LKA': [{
        'date': 'TBA (pending, per IMF)',
        'category': 'IMF Review',
        'event': 'Seventh (expected final) EFF review',
        'detail': (
            "Sri Lanka's combined fifth and sixth EFF reviews were completed May 27, 2026. The IMF's "
            "own end-of-visit statement (June 30, 2026) confirms a seventh review is next but says "
            "mission dates 'will be announced in due course' -- i.e. genuinely pending, not yet fixed."
        ),
        'sources': [
            ('IMF — Executive Board Completes the Combined Fifth and Sixth Reviews (May 27, 2026)', 'https://www.imf.org/en/news/articles/2026/05/27/pr26172-sri-lanka-imf-completes-combined-5th-and-6th-reviews-under-eff'),
            ('IMF — Staff Concludes Visit to Sri Lanka (Jun 30, 2026)', 'https://www.imf.org/en/news/articles/2026/06/30/pr26229-sri-lanka-imf-staff-concludes-visit'),
        ],
    }],
    'BGD': [{
        'date': 'TBA (pending government follow-through)',
        'category': 'IMF Review',
        'event': 'Fifth combined ECF/EFF/RSF review',
        'detail': (
            "The IMF's own 2025 Article IV report states discussions on the fifth review 'are "
            "expected to resume following the formation of the new government' -- the BNP-led "
            "government that took office in February 2026 after the post-Yunus-interim election. No "
            "mission date has been confirmed as of this review."
        ),
        'sources': [
            ('IMF eLibrary — Bangladesh 2025 Article IV Consultation', 'https://www.elibrary.imf.org/view/journals/002/2026/024/article-A001-en.xml'),
        ],
    }],
    'LBN': [{
        'date': '2028 (window: May 1-10)',
        'category': 'Political Transition',
        'event': 'Parliamentary elections postponed from 2026 to 2028',
        'detail': (
            "Lebanon's parliamentary elections, originally due in May 2026, were postponed by two "
            "years: President Aoun and the Interior Minister had set May 1-10, 2026 by decree, but "
            "Parliament then voted in March 2026 to extend its own mandate by two years, citing the "
            "2026 Lebanon war and the need to prepare for a 'post-war' vote. The postponement itself "
            "is a live governance-risk signal worth tracking, independent of the eventual date."
        ),
        'sources': [
            ('Wikipedia — 2028 Lebanese general election', 'https://en.wikipedia.org/wiki/2028_Lebanese_general_election'),
            ("L'Orient Today — Parliament extends its mandate by two years", 'https://today.lorientlejour.com/article/1498203/parliament-extends-its-mandate-by-two-years.html'),
        ],
    }],
    'KWT': [{
        'date': 'By mid-2028',
        'category': 'Political Transition',
        'event': "Nominal cap on the National Assembly's suspension",
        'detail': (
            "The Emir's May 2024 dissolution of the National Assembly and suspension of related "
            "constitutional articles is capped, per the Emir's own decree, at up to four years -- "
            "i.e. a potential return to parliamentary politics (or a further extension) by mid-2028. "
            "No elections have been held since 2024 and none are confirmed before that horizon."
        ),
        'sources': [
            ("Carnegie Endowment — Will Kuwait's Parliamentary Democracy Be Restored, Reformed, or Repudiated?", 'https://carnegieendowment.org/research/2025/03/kuwaits-parliament-suspension-emir-democracy?lang=en'),
        ],
    }],
    'PSE': [{
        'date': 'Tentatively 2027',
        'category': 'Political Transition',
        'event': "Gaza technocratic administration (NCAG) handover to the Palestinian Authority",
        'detail': (
            "Under the US-brokered 20-point Gaza peace framework (UN Security Council Resolution "
            "2803), the National Committee for the Administration of Gaza is meant to hand over to "
            "the Palestinian Authority 'tentatively in 2027' -- but as of mid-2026 NCAG members had "
            "reportedly not been allowed to physically enter Gaza and Hamas had not committed to "
            "disarmament, so the timeline is explicitly provisional, not confirmed."
        ),
        'sources': [
            ('House of Commons Library — Gaza 2026: Board of Peace and National Transitional Committee', 'https://commonslibrary.parliament.uk/research-briefings/cbp-10492/'),
            ('CFR — A Guide to the Gaza Peace Deal', 'https://www.cfr.org/articles/guide-trumps-twenty-point-gaza-peace-deal'),
        ],
    }],
    'TUR': [{
        'date': '2028',
        'category': 'Election',
        'event': 'Next scheduled presidential/parliamentary election',
        'detail': (
            "Erdogan is constitutionally in his final term under the current two-term limit, with "
            "the next election due in 2028. The ruling AKP and its MHP ally have floated a "
            "constitutional amendment to permit a further term but currently lack the parliamentary "
            "supermajority to pass one without opposition votes -- making whether that changes the "
            "actual near-term political catalyst to watch before the scheduled vote itself."
        ),
        'sources': [],
    }],
}
