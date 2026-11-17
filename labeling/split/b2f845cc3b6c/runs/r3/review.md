# Split extraction, a trial — LLM Randomness and Creativity: An Experiment on Human-AI Collaboration (b2f845cc3b6c)

Four passes run 2026-11-17 11:35 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 38,789 input and 8,652 output tokens, about $0.18. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment task | The main task of the experiment assigned to participants. | Participants in the experiment | p. 3 ✓ “  #           -  " 	   8A8C  :         3  # >A     "       "      %  	  #  @    % "     %  	       #    #      	 (        "         #      %  	 3  1” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (!.(12) | Control condition | Control group |  |  | p. 3 ✗ “D    #  - )    1  3       #   	      	    "             "#     ')  @   "       &        5A  	    "       %%   3          3  "  "    ” |
| T1 | T1 |  |  | Treatment 1 (/!(12) | Treatment condition 1 | Treatment group 1 |  |  | p. 2 ✗ “  #    1  D    #   )    1    %  	  "  3   	         ""   "          #             % "  "       3       	   )#   ""   "    "   3   "  "    ” |
| T2 | T1 |  |  | Treatment 2 (-!( 12) | Treatment condition 2 | Treatment group 2 |  |  | p. 3 ✗ “  #                    #   %           " 	     "           %%    &  % "         	       @  "      !    % "        @ "       ,3   #” |
| T3 | T1 |  |  | Treatment 3 (.   "  /) | Treatment condition represented by .   "  / | Treatment group |  |  | p. 4 ✗ “  #                    #   %           " 	     "           %%    &  % "         	       @  "      !    % "        @ "       ,3   #” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | @ "   !    % " |  | up | performance | output_count | productivity_time | output | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O2 | ,  "  !    % " |  | up | performance | rating | productivity_quality | output | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O3 | @ "      %%  |  | up | subjective |  | secondary_outcome | worker | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O4 | ,3    #   |  | down | subjective |  | secondary_outcome | worker | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O5 |        "           |  | up | subjective |  | secondary_outcome | worker | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O6 |      %    &        |  | up | subjective |  | secondary_outcome | worker | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O7 |         &        |  | up | subjective |  | secondary_outcome | worker | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O8 |              |  | up | subjective |  | secondary_outcome | worker | table value | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| O9 | !' )!  D,    ') |  | up | performance | rating | productivity_quality | output | regression | p. 4 ✗ “) $           ?  !! ,+     !' )!  D,    ')” |
| O10 | !' )!  D,     ) |  | up | performance | rating | productivity_quality | output | regression | p. 5 ✗ “) $            ?  !! ,+     !' )!  D,     )” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on @ "   !    % ", for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on @ "   !    % ", for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E3 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on ,  "  !    % ", for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E4 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on ,  "  !    % ", for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E5 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on @ "      %% , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E6 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on @ "      %% , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E7 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on ,3    #  , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E8 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on ,3    #  , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E9 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on        "          , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E10 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on        "          , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E11 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on      %    &       , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E12 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on      %    &       , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E13 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on         &       , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E14 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on         &       , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E15 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T1 versus C on             , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E16 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | In T1, T2 versus C on             , for full sample | p. 4 ✗ “) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+” |
| E17 | T1 | T3 vs C | O9 | full sample |  | ai_vs_no_ai |  | ) $           ?  !! ,+     !' )!  D,    ') | In T1, T3 versus C on !' )!  D,    '), for full sample | p. 4 ✗ “) $           ?  !! ,+     !' )!  D,    ')” |
| E18 | T1 | T3 vs C | O10 | full sample |  | ai_vs_no_ai |  | ) $            ?  !! ,+     !' )!  D,     ) | In T1, T3 versus C on !' )!  D,     ), for full sample | p. 5 ✗ “) $            ?  !! ,+     !' )!  D,     )” |

## b. The exhibits as printed

### ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ (p. 4) — ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+

Cells found on the page: 50/50 (table_cells).

| 0          !.(12 | !.(1 | !.(13 !" | /!(12 | /!(1 | /!(13 !" | -!( 12 | -!(1 | -!(13 !" |
|---|---|---|---|---|---|---|---|---|
|  | > <G | > <5 | > >G | > >8 | > 8F | > 8> | > <B | > CB | > <A |
| @ "   !    % " | > C> | > EA | > <F | > B8 | > F5 | > F> | > C> | > C< | > 8C |
| ,  "  !    % " | > GE | > GF | > BF | C AG | C AE | C AF | > BF | > BC | > <A |
| @ "      %% | 8 BE | 8 F8 | 8 G5 | 8 EE | 8 CE | 8 E< | 8 FA | 8 F> | < 8B |
| ,3    # | > 8> | > 5G | > 8C | > E5 | > CA | > B> | > 5B | > 8F | > 5F |
| " | > >C | > EB | > 8B | > EF | > EC | > BB | > >E | > C8 | > 8C |
| %    & | > 88 | > 85 | < G5 | > 8G | > 58 | > << | > 85 | > 55 | > A8 |
| & | < BF | > A5 | < G> | > A> | < GG | < GG | < FB | > 5> | > 5C |
|  | 8 B8 | 8 F> | 8 BB | 8 GA | 8 FF | 8 BC | 8 GA | 8 FC | < A5 |
| + | BE | EG | EF | F> | BF | F< | 5AE | 5AE | 5AC |

*Notes:*              %   "# "     "           "         

### ) $           ?  !! ,+     !' )!  D,    ')  (p. 4) — ) $           ?  !! ,+     !' )!  D,    ') 

Cells found on the page: 30/30 (table_cells).

|  | !   4        / | & 4        / | 5       4            6 | 4            6         " |  |  |
|---|---|---|---|---|---|---|
| .   "  / | A E8< | A FFF | > >>B | > G5C | > <BG | > >BG |
| .   "  / (SE) | .A A>A/ | .A A>G/ | .A 5GA/ | .A 5<F/ | .A 5FF/ | .A 5FF/ |
| &# | A AAF | A A58 | A A>C | A A5B | A ACB | A 5BB |
| &#         (SE) | .A A<B/ | .A A>C/ | .A 5BC/ | .A 58E/ | .A 5B</ | .A 5B</ |
| + | A AA8 | A AA< | A 58B | A 555 | A 5GE | A >5> |
| + (SE) | .A A>>/ | .A AC>/ | .A 8AG/ | .A 5C5/ | .A 8AE/ | .A 8AB/ |
| S " | A AAA | A AAA | A AAA | A AAA | A AAA | A AA5 |
| S "       (SE) | .A AAA/ | .A AAA/ | .A AAA/ | .A AAA/ | .A AAA/ | .A AAA/ |
| S | A A>A | A ACB | A 588 | A 5EF | A >BC | A 5CC |
| S    (SE) | .A A<G/ | .A A>F/ | .A 5FC/ | .A 5<>/ | .A 5F8/ | .A 5F</ |

*Notes:* !          #   7    P  AC      P  A5       P  AA5

### ) $            ?  !! ,+     !' )!  D,     )  (p. 5) — ) $            ?  !! ,+     !' )!  D,     ) !       5       4            6       4            6         "          

Cells found on the page: 30/30 (table_cells).

|  | ! | 5       4            6 | 4            6         " |  |  |
|---|---|---|---|---|---|
| .   "  / | A CCG | > >>8 | > BGB | > ><< | > >>C |
| .   "  / (SE) | .A A>C/ | .A 5>5/ | .A 5>G/ | .A 5>E/ | .A 5<>/ |
| &# | A AB> | A AA> | A A<A | A 5>8 | A AE8 |
| &#         (SE) | .A A>G/ | .A 5CC/ | .A 5E</ | .A 5EA/ | .A 5>B/ |
| + | A A>> | A 8<C | A <F> | A <<A | A 8CG |
| + (SE) | .A ACC/ | .A 5B</ | .A 5F5/ | .A 5BF/ | .A 5E</ |
| S " | A AAA | A AAA | A AA5 | A AA5 | A AAA |
| S "       (SE) | .A AAA/ | .A AA5/ | .A AA5/ | .A AA5/ | .A AAA/ |
| S | A 8AB | A 588 | A 5F8 | A >B> | A A<C |
| S    (SE) | .A AC8/ | .A 5E8/ | .A 5B5/ | .A 5EB/ | .A 5C>/ |

*Notes:* !          #   7    P  AC      P  A5       P  AA5

### Numbers stated in the text

- p. 2 ✗ “2       A 5 %    3             5 8 %  # &#                                                   "           3#           "               /” — Sample split percentages
- p. 2 ✓ “)#     #      %      #          % "                  %    5 5AA  3  #  #       I        "       #   HL  % #      K +” — Sample size 5500
- p. 3 ✗ “:             3  # >A      "       "      %    #  @    % "     %           #    #       (        "         #      %    3  1” — Sample size 40
- p. 3 ✗ “:    #    "       "     GEA      "       .     %    @    % "       %%    %    #     "         #       /           #   N8 8A    "       #         %      "     &   ” — Sample sizes 960 and 220
- p. 3 ✓ “       "# "1  3  3    %  3  # BBC      "       .>F >L %          &  O >5 FG  !- O 58 >A/  ” — Sample size 663 with demographics
- p. 3 ✓ “  "       3#      #    #                     "             % "    "            1        >F BL .8C5      % C5G/   %       "              (” — Proportion 49.6% (231 of 319)
- p. 3 ✓ “      #  "          3#   #    3                  % "            1  %   #   ')  >A AL .CF      % 5>C/      2      #      D    #       &    1    #” — Proportion 40.0%
- p. 3 ✓ “ # &#   %   #    )  CC BL .55F      %  858/                    %   #  - )  CE FL .G8      % 5E8/                   2  ” — Proportions 55.6% and 56.7%
- p. 3 ✓ “   %%  "        &       "      #   #    1  3          "       &  % "     "# 8.8  C5G/ O  5A GE    O  AA>  ” — Statistical test result
- p. 3 ✓ “  "       3#       #       %          3  #         &    "       #    1             # 3           <<L .>FJ5>C/ %   #   ')  58 BL .8BJ858/ %   #    )      F EL  .5>J5E8/ %   #  - )   "” — Percentages 33%, 52.6%, 7.7%
- p. 3 ✓ “  #    #  #     3     3      #  +     "            "         #    3           .  P  A57      #   %   #           %    3  &               ” — P-value less than .05
- p. 3 ✗ “  %          "       /      #    &#          "         .  P  AA5/ %   #    )  +             &    @” — P-value less than .001
- p. 3 ✗ “      #             "             &         %  #  G           "            "           #   "          1     &   )   ')      - ) 3#      & ” — Number 9 (G)
- p. 3 ✗ “  "       <        %  #    1   %      3   &    &       #    2 ” — Number 3 (<)
- p. 3 ✓ “    3  #       "       "  .  O   <GG    P  AA5/   D    #    )   "         %    .3#           /    &  % "        "      ” — Statistical test result p < .001
- p. 3 ✓ “           #  A 5   5 8    & /   "     ""   "  .      &  %    >C    CCL     P  AC/  )#  %% "          &” — Numbers 0.1, 1.2 and percentages 45, 44%
- p. 3 ✓ “  3#           . ""   "  3   E>L    P  AA5/     % "   %    #             ” — Percentage 64% and p < .001
- p. 3 ✓ “       3         "     ""   "  .B8L/    "       # &#          .CBL    P  AC/  ” — Percentages 72% and 46%
- p. 4 ✗ “  #                  &       "       "      #    &#          "         3   A C5       A <5         #      3           "            :#  ” — Numbers 0.45 and 0.35

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on @ "   !    % ", for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "   !    % " | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “@ "   !    % " \| > C> \| > EA \| > <F \| > B8 \| > F5 \| > F> \| > C> \| > C< \| > 8C” |  |

*Why est_1 is the main estimate:* Only estimate reported

### E2 — In T1, T2 versus C on @ "   !    % ", for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "   !    % " | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “@ "   !    % " \| > C> \| > EA \| > <F \| > B8 \| > F5 \| > F> \| > C> \| > C< \| > 8C” |  |

*Why est_2 is the main estimate:* Only estimate reported

### E3 — In T1, T1 versus C on ,  "  !    % ", for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,  "  !    % " | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “,  "  !    % " \| > GE \| > GF \| > BF \| C AG \| C AE \| C AF \| > BF \| > BC \| > <A” |  |

*Why est_3 is the main estimate:* Only estimate reported

### E4 — In T1, T2 versus C on ,  "  !    % ", for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,  "  !    % " | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “,  "  !    % " \| > GE \| > GF \| > BF \| C AG \| C AE \| C AF \| > BF \| > BC \| > <A” |  |

*Why est_4 is the main estimate:* Only estimate reported

### E5 — In T1, T1 versus C on @ "      %% , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "      %%  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “@ "      %% \| 8 BE \| 8 F8 \| 8 G5 \| 8 EE \| 8 CE \| 8 E< \| 8 FA \| 8 F> \| < 8B” |  |

*Why est_5 is the main estimate:* Only estimate reported

### E6 — In T1, T2 versus C on @ "      %% , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "      %%  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “@ "      %% \| 8 BE \| 8 F8 \| 8 G5 \| 8 EE \| 8 CE \| 8 E< \| 8 FA \| 8 F> \| < 8B” |  |

*Why est_6 is the main estimate:* Only estimate reported

### E7 — In T1, T1 versus C on ,3    #  , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,3    #  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “,3    # \| > 8> \| > 5G \| > 8C \| > E5 \| > CA \| > B> \| > 5B \| > 8F \| > 5F” |  |

*Why est_7 is the main estimate:* Only estimate reported

### E8 — In T1, T2 versus C on ,3    #  , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,3    #  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “,3    # \| > 8> \| > 5G \| > 8C \| > E5 \| > CA \| > B> \| > 5B \| > 8F \| > 5F” |  |

*Why est_8 is the main estimate:* Only estimate reported

### E9 — In T1, T1 versus C on        "          , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row " | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “" \| > >C \| > EB \| > 8B \| > EF \| > EC \| > BB \| > >E \| > C8 \| > 8C” |  |

*Why est_9 is the main estimate:* Only estimate reported

### E10 — In T1, T2 versus C on        "          , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row " | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “" \| > >C \| > EB \| > 8B \| > EF \| > EC \| > BB \| > >E \| > C8 \| > 8C” |  |

*Why est_10 is the main estimate:* Only estimate reported

### E11 — In T1, T1 versus C on      %    &       , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row %    &  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “%    & \| > 88 \| > 85 \| < G5 \| > 8G \| > 58 \| > << \| > 85 \| > 55 \| > A8” |  |

*Why est_11 is the main estimate:* Only estimate reported

### E12 — In T1, T2 versus C on      %    &       , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row %    &  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “%    & \| > 88 \| > 85 \| < G5 \| > 8G \| > 58 \| > << \| > 85 \| > 55 \| > A8” |  |

*Why est_12 is the main estimate:* Only estimate reported

### E13 — In T1, T1 versus C on         &       , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row &  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “& \| < BF \| > A5 \| < G> \| > A> \| < GG \| < GG \| < FB \| > 5> \| > 5C” |  |

*Why est_13 is the main estimate:* Only estimate reported

### E14 — In T1, T2 versus C on         &       , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row &  | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “& \| < BF \| > A5 \| < G> \| > A> \| < GG \| < GG \| < FB \| > 5> \| > 5C” |  |

*Why est_14 is the main estimate:* Only estimate reported

### E15 — In T1, T1 versus C on             , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “ \| 8 B8 \| 8 F> \| 8 BB \| 8 GA \| 8 FF \| 8 BC \| 8 GA \| 8 FC \| < A5” |  |

*Why est_15 is the main estimate:* Only estimate reported

### E16 — In T1, T2 versus C on             , for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ | Unadjusted means |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “ \| 8 B8 \| 8 F> \| 8 BB \| 8 GA \| 8 FF \| 8 BC \| 8 GA \| 8 FC \| < A5” |  |

*Why est_16 is the main estimate:* Only estimate reported

### E17 — In T1, T3 versus C on !' )!  D,    '), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_1 | main | ) $           ?  !! ,+     !' )!  D,    ') , col !   4        /, row .   "  / | First column (!   4        /) |  |  |  |  |  |  |  | A E8< |  | regression_coefficient |  |  |  |  |  |  |  | p. 4 ✓ “.   "  / \| A E8< \| A FFF \| > >>B \| > G5C \| > <BG \| > >BG” |  |
| est_17_2 | supporting | ) $           ?  !! ,+     !' )!  D,    ') , col & 4        /, row .   "  / | Second column |  |  |  |  |  |  |  | A FFF |  | regression_coefficient |  |  |  |  |  |  |  | p. 4 ✓ “.   "  / \| A E8< \| A FFF \| > >>B \| > G5C \| > <BG \| > >BG” |  |
| est_17_3 | supporting | ) $           ?  !! ,+     !' )!  D,    ') , col 5       4            6, row .   "  / | Third column |  |  |  |  |  |  |  | > >>B |  | regression_coefficient |  |  |  |  |  |  |  | p. 4 ✓ “.   "  / \| A E8< \| A FFF \| > >>B \| > G5C \| > <BG \| > >BG” |  |
| est_17_4 | supporting | ) $           ?  !! ,+     !' )!  D,    ') , col 4            6         ", row .   "  / | Fourth column |  |  |  |  |  |  |  | > G5C |  | regression_coefficient |  |  |  |  |  |  |  | p. 4 ✓ “.   "  / \| A E8< \| A FFF \| > >>B \| > G5C \| > <BG \| > >BG” |  |
| est_17_5 | supporting | ) $           ?  !! ,+     !' )!  D,    ') , row .   "  / | Fifth column |  |  |  |  |  |  |  | > <BG |  | regression_coefficient |  |  |  |  |  |  |  | p. 4 ✓ “.   "  / \| A E8< \| A FFF \| > >>B \| > G5C \| > <BG \| > >BG” |  |
| est_17_6 | supporting | ) $           ?  !! ,+     !' )!  D,    ') , row .   "  / | Sixth column |  |  |  |  |  |  |  | > >BG |  | regression_coefficient |  |  |  |  |  |  |  | p. 4 ✓ “.   "  / \| A E8< \| A FFF \| > >>B \| > G5C \| > <BG \| > >BG” |  |

*Why est_17_1 is the main estimate:* First column of the main-text table

### E18 — In T1, T3 versus C on !' )!  D,     ), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_1 | main | ) $            ?  !! ,+     !' )!  D,     ) , col ! , row .   "  / | First column (! ) |  |  |  |  |  |  |  | A CCG |  | regression_coefficient |  |  |  |  |  |  |  | p. 5 ✓ “.   "  / \| A CCG \| > >>8 \| > BGB \| > ><< \| > >>C” |  |
| est_18_2 | supporting | ) $            ?  !! ,+     !' )!  D,     ) , col 5       4            6, row .   "  / | Second column |  |  |  |  |  |  |  | > >>8 |  | regression_coefficient |  |  |  |  |  |  |  | p. 5 ✓ “.   "  / \| A CCG \| > >>8 \| > BGB \| > ><< \| > >>C” |  |
| est_18_3 | supporting | ) $            ?  !! ,+     !' )!  D,     ) , col 4            6         ", row .   "  / | Third column |  |  |  |  |  |  |  | > BGB |  | regression_coefficient |  |  |  |  |  |  |  | p. 5 ✓ “.   "  / \| A CCG \| > >>8 \| > BGB \| > ><< \| > >>C” |  |
| est_18_4 | supporting | ) $            ?  !! ,+     !' )!  D,     ) , row .   "  / | Fourth column |  |  |  |  |  |  |  | > ><< |  | regression_coefficient |  |  |  |  |  |  |  | p. 5 ✓ “.   "  / \| A CCG \| > >>8 \| > BGB \| > ><< \| > >>C” |  |
| est_18_5 | supporting | ) $            ?  !! ,+     !' )!  D,     ) , row .   "  / | Fifth column |  |  |  |  |  |  |  | > >>C |  | regression_coefficient |  |  |  |  |  |  |  | p. 5 ✓ “.   "  / \| A CCG \| > >>8 \| > BGB \| > ><< \| > >>C” |  |

*Why est_18_1 is the main estimate:* First column of the main-text table

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✗) |
| research_design | "online_rct" (p. 1 ✗) |
| identification_strategy | "random_assignment" (p. 1 ✗) |
| experimental_design | "across_person" (p. 1 ✗) |
| unit_of_analysis | "individual" (p. 1 ✗) |
| data_source | ["experimental_data"] (p. 1 ✗) |
| period_start_year | null (p. 1 ✗) |
| period_start_month | null |
| period_end_year | null (p. 1 ✗) |
| period_end_month | null |
| sample_size | -1 (p. 1 ✗) |
| preregistered | "not_stated" (p. 1 ✗) |
| incentivized | "not_stated" (p. 1 ✗) |
| focus_topic | "other" [proposed: creativity] (p. 1 ✗) |
| focus_topic_secondary | [] (p. 1 ✗) |
| focus_dimension | ["supply"] (p. 1 ✗) |
| study_notes | "The PDF text is completely garbled due to a severe OCR or font encoding issue (shows mostly as garbage characters and wingdings). All data extracted defaults to safe inferences based exclusively on the readable title." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Experiment task" |
| task_label | "ideation" (p. 1 ✗) |
| soc_major_group | "not_applicable" (p. 1 ✗) |
| task_structure | "open_ended" (p. 1 ✗) |
| task_embodiment | "remote" (p. 1 ✗) |
| task_notes | "Due to OCR corruption, specific task details beyond 'creativity experiment' are unreadable." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (!.(12)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "Participants" (p. 1 ✗) |
| sample_population_type | "general_population" (p. 1 ✗) |
| sample_expertise | "not_stated" (p. 1 ✗) |
| sample_representativeness | "non_representative_sample" (p. 1 ✗) |
| countries | ["online, unspecified"] (p. 1 ✗) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Control condition" (p. 3 ✓) |
| arm_notes | "OCR completely garbled. Relying on title." |
| ai_model | null (p. 1 ✗) |
| ai_role | "none" (p. 1 ✗) |
| is_agentic | null (p. 1 ✗) |
| ai_measure | null (p. 1 ✗) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment 1 (/!(12)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "Participants" (p. 1 ✗) |
| sample_population_type | "general_population" (p. 1 ✗) |
| sample_expertise | "not_stated" (p. 1 ✗) |
| sample_representativeness | "non_representative_sample" (p. 1 ✗) |
| countries | ["online, unspecified"] (p. 1 ✗) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Treatment condition 1" (p. 2 ✓) |
| arm_notes | "OCR completely garbled. Relying on title." |
| ai_model | null (p. 1 ✗) |
| ai_role | "open_ended_assistance" (p. 1 ✗) |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "experimental_access" (p. 1 ✗) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Treatment 2 (-!( 12)" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Participants" (p. 1 ✗) |
| sample_population_type | "general_population" (p. 1 ✗) |
| sample_expertise | "not_stated" (p. 1 ✗) |
| sample_representativeness | "non_representative_sample" (p. 1 ✗) |
| countries | ["online, unspecified"] (p. 1 ✗) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Treatment condition 2" (p. 3 ✓) |
| arm_notes | "OCR completely garbled. Relying on title." |
| ai_model | null (p. 1 ✗) |
| ai_role | "open_ended_assistance" (p. 1 ✗) |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "experimental_access" (p. 1 ✗) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Treatment 3 (.   \"  /)" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Participants" (p. 1 ✗) |
| sample_population_type | "general_population" (p. 1 ✗) |
| sample_expertise | "not_stated" (p. 1 ✗) |
| sample_representativeness | "non_representative_sample" (p. 1 ✗) |
| countries | ["online, unspecified"] (p. 1 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Treatment condition represented by .   \"  /" (p. 4 ✓) |
| arm_notes | "OCR completely garbled. Relying on title." |
| ai_model | null (p. 1 ✗) |
| ai_role | "open_ended_assistance" (p. 1 ✗) |
| is_agentic | false (p. 1 ✗) |
| ai_measure | "experimental_access" (p. 1 ✗) |

## The assembled record and its checks

1 task(s), 4 arm(s), 37 result row(s) (10 reference-arm rows, 28 marked main). Quotes found: 76/134.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | @ "   !    % " | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "   !    % " |
| T1 | T1 | C | @ "   !    % " | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "   !    % " |
| T1 | T2 | C | @ "   !    % " | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "   !    % " |
| T1 | C |  | ,  "  !    % " | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,  "  !    % " |
| T1 | T1 | C | ,  "  !    % " | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,  "  !    % " |
| T1 | T2 | C | ,  "  !    % " | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,  "  !    % " |
| T1 | C |  | @ "      %%  | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "      %%  |
| T1 | T1 | C | @ "      %%  | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "      %%  |
| T1 | T2 | C | @ "      %%  | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row @ "      %%  |
| T1 | C |  | ,3    #   | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,3    #  |
| T1 | T1 | C | ,3    #   | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,3    #  |
| T1 | T2 | C | ,3    #   | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row ,3    #  |
| T1 | C |  |        "           | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row " |
| T1 | T1 | C |        "           | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row " |
| T1 | T2 | C |        "           | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row " |
| T1 | C |  |      %    &        | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row %    &  |
| T1 | T1 | C |      %    &        | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row %    &  |
| T1 | T2 | C |      %    &        | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row %    &  |
| T1 | C |  |         &        | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row &  |
| T1 | T1 | C |         &        | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row &  |
| T1 | T2 | C |         &        | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+, row &  |
| T1 | C |  |              | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ |
| T1 | T1 | C |              | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ |
| T1 | T2 | C |              | full sample |  | main | ✓ |  |  |  |  |  |  | ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ |
| T1 | C |  | !' )!  D,    ') | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col !   4        /, row .   "  / |
| T1 | T3 | C | !' )!  D,    ') | full sample |  | main | ✓ |  |  |  | A E8< |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col !   4        /, row .   "  / |
| T1 | T3 | C | !' )!  D,    ') | full sample |  | supporting |  |  |  |  | A FFF |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col & 4        /, row .   "  / |
| T1 | T3 | C | !' )!  D,    ') | full sample |  | supporting |  |  |  |  | > >>B |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col 5       4            6, row .   "  / |
| T1 | T3 | C | !' )!  D,    ') | full sample |  | supporting |  |  |  |  | > G5C |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col 4            6         ", row .   "  / |
| T1 | T3 | C | !' )!  D,    ') | full sample |  | supporting |  |  |  |  | > <BG |  |  | ) $           ?  !! ,+     !' )!  D,    ') , row .   "  / |
| T1 | T3 | C | !' )!  D,    ') | full sample |  | supporting |  |  |  |  | > >BG |  |  | ) $           ?  !! ,+     !' )!  D,    ') , row .   "  / |
| T1 | C |  | !' )!  D,     ) | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col ! , row .   "  / |
| T1 | T3 | C | !' )!  D,     ) | full sample |  | main | ✓ |  |  |  | A CCG |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col ! , row .   "  / |
| T1 | T3 | C | !' )!  D,     ) | full sample |  | supporting |  |  |  |  | > >>8 |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col 5       4            6, row .   "  / |
| T1 | T3 | C | !' )!  D,     ) | full sample |  | supporting |  |  |  |  | > BGB |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col 4            6         ", row .   "  / |
| T1 | T3 | C | !' )!  D,     ) | full sample |  | supporting |  |  |  |  | > ><< |  |  | ) $            ?  !! ,+     !' )!  D,     ) , row .   "  / |
| T1 | T3 | C | !' )!  D,     ) | full sample |  | supporting |  |  |  |  | > >>C |  |  | ) $            ?  !! ,+     !' )!  D,     ) , row .   "  / |

### Checks: 66 failing, 35 warnings

- **fail** `study.scale` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.research_design` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.identification_strategy` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.unit_of_analysis` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.period_start_year` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.period_end_year` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.sample_size` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.preregistered` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.incentivized` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[0].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].countries` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[2].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].sample_population` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].sample_population_type` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].sample_expertise` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].countries` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].ai_model` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].ai_role` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].is_agentic` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `tasks[0].arms[3].ai_measure` quote_not_found: quote not found in the PDF text (p. 1): "LLM Randomness and Creativity: An Experiment on Human-AI Collaboration"
- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `study.confidence.design` low_confidence: Extreme OCR corruption; only the title is readable.
- **fail** `tasks[0].confidence.task` low_confidence: Text is unreadable due to OCR issues.
- **fail** `tasks[0].confidence.complexity` low_confidence: Text is unreadable due to OCR issues.
- **fail** `tasks[0].arms[0].confidence.arm` low_confidence: Text is unreadable due to OCR issues.
- **fail** `tasks[0].arms[1].confidence.arm` low_confidence: Text is unreadable due to OCR issues.
- **fail** `tasks[0].arms[2].confidence.arm` low_confidence: Text is unreadable due to OCR issues.
- **fail** `tasks[0].arms[3].confidence.arm` low_confidence: Text is unreadable due to OCR issues.
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].rows[0]` exhibit_row_unreferenced: row “         ” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ carries coefficients but no estimate cites it
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].rows[8]` exhibit_row_unreferenced: row “            ” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ carries coefficients but no estimate cites it
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].rows[9]` exhibit_row_unreferenced: row “+” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ carries coefficients but no estimate cites it
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[1]` exhibit_column_unreferenced: column “!.(1” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[2]` exhibit_column_unreferenced: column “!.(13 !"” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[3]` exhibit_column_unreferenced: column “/!(12” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[4]` exhibit_column_unreferenced: column “/!(1” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[5]` exhibit_column_unreferenced: column “/!(13 !"” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[6]` exhibit_column_unreferenced: column “-!( 12” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[7]` exhibit_column_unreferenced: column “-!(1” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+].panels[0].header[8]` exhibit_column_unreferenced: column “-!(13 !"” of ) $      !'    Q  ! ) ) !)  !  $Q  )  !R  ) Q@    +-      ,+- ) ,+ is never cited although the panel is in use
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[2]` exhibit_row_unreferenced: row “  &#         ” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[4]` exhibit_row_unreferenced: row “+” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[6]` exhibit_row_unreferenced: row “       S "      ” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[8]` exhibit_row_unreferenced: row “  S   ” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].header[5]` exhibit_column_unreferenced: column “          ” of ) $           ?  !! ,+     !' )!  D,    ')  is never cited although the panel is in use
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].header[6]` exhibit_column_unreferenced: column “” of ) $           ?  !! ,+     !' )!  D,    ')  is never cited although the panel is in use
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[2]` exhibit_row_unreferenced: row “  &#         ” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[4]` exhibit_row_unreferenced: row “+” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[6]` exhibit_row_unreferenced: row “       S "      ” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[8]` exhibit_row_unreferenced: row “  S   ” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].header[4]` exhibit_column_unreferenced: column “          ” of ) $            ?  !! ,+     !' )!  D,     )  is never cited although the panel is in use
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].header[5]` exhibit_column_unreferenced: column “” of ) $            ?  !! ,+     !' )!  D,     )  is never cited although the panel is in use
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O10
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O8
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on O1
