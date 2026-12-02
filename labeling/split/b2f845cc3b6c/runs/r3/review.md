# Split extraction, a trial — LLM Randomness and Creativity: An Experiment on Human-AI Collaboration (b2f845cc3b6c)

Four passes run 2026-11-30 23:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 42,550 input and 11,302 output tokens, about $0.22. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | ')  | Participants complete a creative task in an RCT setting. | Participants | p. 3 ✓ “         !' )!  ! 		              "                        )       5         	             "  "     &  #      &   %           	         #      	            #                %                     " 	       #     1                %  "                                     "       3#      #     #                       "                    % "    "            1        >F BL .8C5      % C5G/   %        "              (      #          !  " % "        %      #   "           3#    #     3                               &  % "            1  %    #   ')  >A AL .CF      % 5>C/ ” |
| T2 |  )  | Participants complete another creative writing task (CRT). | Participants | p. 3 ✓ “D    #  - )    1  3        #    	    	    "                  "#     ')  @    "       &         5A   	    "        %%     3          3  "  "        #  	        	   	 	      3      	    "       "      3        &         3          &    #          "     " 	                "          &#               "        "    &        	    "      #    3         "          	                :” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_concurrent | Control | Control condition without AI tool | Control participants |  |  | p. 2 ✓ “  #                  3  #    #     3    # &#       	      )#   " 	      <         %  #     1   %       3    &    &       #    2                    #         "       "                            +” |
| T1 | T1, T2 |  |  | AI Access |   &#     	      | Treated participants |  |  | p. 4 ✓ “  &#     	      A AAF  .A A<B/  A A58  .A A>C/  A A>C  .A 5BC/  A A5B  .A 58E/ A ACB  .A 5B</  A 5BB  .A 5B</” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | !   4        /          |  | down | performance | duration | productivity_time | worker | Regression analysis measure | p. 4 ✓ “!   4         /           & 4         /         5       4            6	       4             6         "                     ” |
| O2 | & 4        /          |  | up | performance | output_count | productivity_time | worker | Regression analysis measure | p. 4 ✓ “& 4         /        ” |
| O3 | 5       4            6         |  | up | performance | rating | productivity_quality | output | Regression analysis rating | p. 4 ✓ “5       4            6	      ” |
| O4 | 4            6         "           |  | up | performance | rating | productivity_quality | output | Regression analysis rating | p. 4 ✓ “4             6         "         ” |
| O5 |             |  | up | performance | rating | productivity_quality | output | Regression analysis score | p. 4 ✓ “           .     "   / A E8<    .A A>A/   ” |
| O6 | !          |  | down | performance | duration | productivity_time | worker | Regression analysis measure | p. 5 ✓ “!  	     5       4            6	      4            6         "                      .   ” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | ) $           ?  !! ,+     !' )!  D,    ')  | In '),   &#     	     versus Control on !   4        /         . | p. 4 ✗ “  &#     	      A AAF  .A A<B/” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | ) $           ?  !! ,+     !' )!  D,    ')  | In '),   &#     	     versus Control on & 4        /         . | p. 4 ✓ “ A A58  .A A>C/” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | ) $           ?  !! ,+     !' )!  D,    ')  | In '),   &#     	     versus Control on 5       4            6        . | p. 4 ✓ “ A A>C  .A 5BC/” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | ) $           ?  !! ,+     !' )!  D,    ')  | In '),   &#     	     versus Control on 4            6         "          . | p. 4 ✓ “ A A5B  .A 58E/” |
| E5 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | ) $           ?  !! ,+     !' )!  D,    ')  | In '),   &#     	     versus Control on            . | p. 4 ✓ “A ACB  .A 5B</” |
| E6 | T2 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | ) $            ?  !! ,+     !' )!  D,     )  | In  ),   &#     	     versus Control on !         . | p. 5 ✗ “  &#     	      A AB> .A A>G/” |
| E7 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | ) $            ?  !! ,+     !' )!  D,     )  | In  ),   &#     	     versus Control on 5       4            6        . | p. 5 ✓ “A AA> .A 5CC/” |
| E8 | T2 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | ) $            ?  !! ,+     !' )!  D,     )  | In  ),   &#     	     versus Control on 4            6         "          . | p. 5 ✓ “A A<A .A 5E</” |
| E9 | T2 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | ) $            ?  !! ,+     !' )!  D,     )  | In  ),   &#     	     versus Control on            . | p. 5 ✓ “ A 5>8 .A 5EA/” |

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

- p. 2 ✓ “2       A 5 %    3             5 8 %  # &#                                                   "           3#           "               /” — Sample split percentages
- p. 2 ✓ “)#     #      %      #          % "                  %    5 5AA  3  #  #       I        "       #   HL  % #      K +” — Sample size 5500
- p. 3 ✓ “:             3  # >A      "       "      %    #  @    % "     %           #    #       (        "         #      %    3  1” — Sample size 40
- p. 3 ✓ “:    #    "       "     GEA      "       .     %    @    % "       %%    %    #     "         #       /           #   N8 8A    "       #         %      "     &   ” — Sample sizes 960 and 220
- p. 3 ✓ “       "# "1  3  3    %  3  # BBC      "       .>F >L %          &  O >5 FG  !- O 58 >A/  ” — Sample size 663 with demographics
- p. 3 ✓ “  "       3#      #    #                     "             % "    "            1        >F BL .8C5      % C5G/   %       "              (” — Proportion 49.6% (231 of 319)
- p. 3 ✓ “      #  "          3#   #    3                  % "            1  %   #   ')  >A AL .CF      % 5>C/      2      #      D    #       &    1    #” — Proportion 40.0%
- p. 3 ✓ “ # &#   %   #    )  CC BL .55F      %  858/                    %   #  - )  CE FL .G8      % 5E8/                   2  ” — Proportions 55.6% and 56.7%
- p. 3 ✓ “   %%  "        &       "      #   #    1  3          "       &  % "     "# 8.8  C5G/ O  5A GE    O  AA>  ” — Statistical test result
- p. 3 ✓ “  "       3#       #       %          3  #         &    "       #    1             # 3           <<L .>FJ5>C/ %   #   ')  58 BL .8BJ858/ %   #    )      F EL  .5>J5E8/ %   #  - )   "” — Percentages 33%, 52.6%, 7.7%
- p. 3 ✓ “  #    #  #     3     3      #  +     "            "         #    3           .  P  A57      #   %   #           %    3  &               ” — P-value less than .05
- p. 3 ✓ “  %          "       /      #    &#          "         .  P  AA5/ %   #    )  +             &    @” — P-value less than .001
- p. 3 ✓ “      #             "             &         %  #  G           "            "           #   "          1     &   )   ')      - ) 3#      & ” — Number 9 (G)
- p. 3 ✓ “  "       <        %  #    1   %      3   &    &       #    2 ” — Number 3 (<)
- p. 3 ✓ “    3  #       "       "  .  O   <GG    P  AA5/   D    #    )   "         %    .3#           /    &  % "        "      ” — Statistical test result p < .001
- p. 3 ✓ “           #  A 5   5 8    & /   "     ""   "  .      &  %    >C    CCL     P  AC/  )#  %% "          &” — Numbers 0.1, 1.2 and percentages 45, 44%
- p. 3 ✓ “  3#           . ""   "  3   E>L    P  AA5/     % "   %    #             ” — Percentage 64% and p < .001
- p. 3 ✓ “       3         "     ""   "  .B8L/    "       # &#          .CBL    P  AC/  ” — Percentages 72% and 46%
- p. 4 ✓ “  #                  &       "       "      #    &#          "         3   A C5       A <5         #      3           "            :#  ” — Numbers 0.45 and 0.35

## c. The estimates mapped to the estimands

### E1 — In '),   &#     	 
   versus Control on !   4        /         .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | ) $           ?  !! ,+     !' )!  D,    ') , col !   4        /, row &# | Regression analysis |  |  |  |  |  |  |  | A AAF |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 4 ✗ “A AAF” |  |

*Why E1_1 is the main estimate:* It is the main results table for Task 1.

### E2 — In '),   &#     	 
   versus Control on & 4        /         .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | ) $           ?  !! ,+     !' )!  D,    ') , col & 4        /, row &# | Regression analysis |  |  |  |  |  |  |  | A A58 |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 4 ✓ “A A58” |  |

*Why E2_1 is the main estimate:* It is the main results table for Task 1.

### E3 — In '),   &#     	 
   versus Control on 5       4            6        .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | ) $           ?  !! ,+     !' )!  D,    ') , col 5       4            6, row &# | Regression analysis |  |  |  |  |  |  |  | A A>C |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 4 ✗ “A A>C” |  |

*Why E3_1 is the main estimate:* It is the main results table for Task 1.

### E4 — In '),   &#     	 
   versus Control on 4            6         "          .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | ) $           ?  !! ,+     !' )!  D,    ') , col 4            6         ", row &# | Regression analysis |  |  |  |  |  |  |  | A A5B |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 4 ✓ “A A5B” |  |

*Why E4_1 is the main estimate:* It is the main results table for Task 1.

### E5 — In '),   &#     	 
   versus Control on            .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | ) $           ?  !! ,+     !' )!  D,    ') , row &# | Regression analysis |  |  |  |  |  |  |  | A ACB |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 4 ✗ “A ACB” |  |

*Why E5_1 is the main estimate:* It is the main results table for Task 1.

### E6 — In  ),   &#     	 
   versus Control on !         .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | ) $            ?  !! ,+     !' )!  D,     ) , col !, row &# | Regression analysis |  |  |  |  |  |  |  | A AB> |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 5 ✗ “A AB>” |  |

*Why E6_1 is the main estimate:* It is the main results table for Task 2.

### E7 — In  ),   &#     	 
   versus Control on 5       4            6        .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | ) $            ?  !! ,+     !' )!  D,     ) , col 5       4            6, row &# | Regression analysis |  |  |  |  |  |  |  | A AA> |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 5 ✗ “A AA>” |  |

*Why E7_1 is the main estimate:* It is the main results table for Task 2.

### E8 — In  ),   &#     	 
   versus Control on 4            6         "          .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | ) $            ?  !! ,+     !' )!  D,     ) , col 4            6         ", row &# | Regression analysis |  |  |  |  |  |  |  | A A<A |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 5 ✗ “A A<A” |  |

*Why E8_1 is the main estimate:* It is the main results table for Task 2.

### E9 — In  ),   &#     	 
   versus Control on            .

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | ) $            ?  !! ,+     !' )!  D,     ) , row &# | Regression analysis |  |  |  |  |  |  |  | A 5>8 |  | regression_coefficient | outcome_units |  |  |  |  |  |  | p. 5 ✓ “A 5>8” |  |

*Why E9_1 is the main estimate:* It is the main results table for Task 2.

### Effect estimates in the exhibits that belong to no estimand

- ) $           ?  !! ,+     !' )!  D,    ') , row &#, column 6: Effect of AI on an unnamed outcome for Task 1
- ) $            ?  !! ,+     !' )!  D,     ) , row &#, column 5: Effect of AI on an unnamed outcome for Task 2

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✗) |
| research_design | "online_rct" (p. 2 ✗) |
| identification_strategy | "random_assignment" (p. 2 ✗) |
| experimental_design | "across_person" (p. 2 ✗) |
| unit_of_analysis | "individual" (p. 2 ✗) |
| data_source | ["experimental_data"] (p. 2 ✗) |
| period_start_year | 2023 (p. 2 ✗) |
| period_start_month | 12 |
| period_end_year | 2023 (p. 2 ✗) |
| period_end_month | 12 |
| sample_size | 1000 (p. 2 ✗) |
| preregistered | "yes" (p. 2 ✗) |
| preregistration_id | "#153925" (p. 2 ✗) |
| also_reported_in | null |
| incentivized | "no" (p. 2 ✗) |
| focus_topic | "other" [proposed: creativity] (p. 1 ✗) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✗) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Alternative Uses Task" |
| task_label | "thinking_creatively" (p. 2 ✗) |
| soc_major_group | "not_applicable" (p. 2 ✗) |
| task_structure | "open_ended" (p. 2 ✗) |
| task_embodiment | "remote" (p. 2 ✗) |
| task_notes | "Alternative Uses Task" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "UK-based Prolific participants" (p. 2 ✗) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✗) |
| sample_expertise | "novice" (p. 2 ✗) |
| sample_representativeness | "non_representative_sample" (p. 2 ✗) |
| countries | ["UK"] (p. 2 ✗) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Control condition without AI tool" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Access" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "UK-based Prolific participants" (p. 2 ✗) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✗) |
| sample_expertise | "novice" (p. 2 ✗) |
| sample_representativeness | "non_representative_sample" (p. 2 ✗) |
| countries | ["UK"] (p. 2 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "  &#     \t \n   " (p. 4 ✓) |
| arm_notes | "The prompt groups two AI conditions (Low and High Temp) into one T1 'AI Access' arm." |
| ai_model | "GPT-4 via the OpenAI API" (p. 2 ✗) |
| ai_role | "ai_prepares_inputs" (p. 2 ✗) |
| ai_use_required | "required" (p. 2 ✗) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 2 ✗) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Creative Writing Task" |
| task_label | "thinking_creatively" (p. 2 ✗) |
| soc_major_group | "27" (p. 2 ✗) |
| task_structure | "open_ended" (p. 2 ✗) |
| task_embodiment | "remote" (p. 2 ✗) |
| task_notes | "Creative Writing Task" |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 2 ✓) |
| sample_population | "UK-based Prolific participants" (p. 2 ✗) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✗) |
| sample_expertise | "novice" (p. 2 ✗) |
| sample_representativeness | "non_representative_sample" (p. 2 ✗) |
| countries | ["UK"] (p. 2 ✗) |
| n_arm | null (p. 2 ✓) |
| arm_description | "Control condition without AI tool" (p. 2 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✗) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI Access" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "UK-based Prolific participants" (p. 2 ✗) |
| sample_population_type | "crowdworkers_online_panel" (p. 2 ✗) |
| sample_expertise | "novice" (p. 2 ✗) |
| sample_representativeness | "non_representative_sample" (p. 2 ✗) |
| countries | ["UK"] (p. 2 ✗) |
| n_arm | null (p. 4 ✓) |
| arm_description | "  &#     \t \n   " (p. 4 ✓) |
| arm_notes | "The prompt groups two AI conditions (Low and High Temp) into one T1 'AI Access' arm." |
| ai_model | "GPT-4 via the OpenAI API" (p. 2 ✗) |
| ai_role | "ai_prepares_inputs" (p. 2 ✗) |
| ai_use_required | "required" (p. 2 ✗) |
| is_agentic | false (p. 2 ✗) |
| ai_measure | "experimental_access" (p. 2 ✗) |

## The assembled record and its checks

2 task(s), 4 arm(s), 18 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 27/101.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | !   4        /          | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col !   4        /, row &# |
| T1 | T1 | C | !   4        /          | full sample |  | main | ✓ |  |  |  | A AAF |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col !   4        /, row &# |
| T1 | C |  | & 4        /          | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col & 4        /, row &# |
| T1 | T1 | C | & 4        /          | full sample |  | main | ✓ |  |  |  | A A58 |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col & 4        /, row &# |
| T1 | C |  | 5       4            6         | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col 5       4            6, row &# |
| T1 | T1 | C | 5       4            6         | full sample |  | main | ✓ |  |  |  | A A>C |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col 5       4            6, row &# |
| T1 | C |  | 4            6         "           | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col 4            6         ", row &# |
| T1 | T1 | C | 4            6         "           | full sample |  | main | ✓ |  |  |  | A A5B |  |  | ) $           ?  !! ,+     !' )!  D,    ') , col 4            6         ", row &# |
| T1 | C |  |             | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $           ?  !! ,+     !' )!  D,    ') , row &# |
| T1 | T1 | C |             | full sample |  | main | ✓ |  |  |  | A ACB |  |  | ) $           ?  !! ,+     !' )!  D,    ') , row &# |
| T2 | C |  | !          | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col !, row &# |
| T2 | T1 | C | !          | full sample |  | main | ✓ |  |  |  | A AB> |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col !, row &# |
| T2 | C |  | 5       4            6         | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col 5       4            6, row &# |
| T2 | T1 | C | 5       4            6         | full sample |  | main | ✓ |  |  |  | A AA> |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col 5       4            6, row &# |
| T2 | C |  | 4            6         "           | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col 4            6         ", row &# |
| T2 | T1 | C | 4            6         "           | full sample |  | main | ✓ |  |  |  | A A<A |  |  | ) $            ?  !! ,+     !' )!  D,     ) , col 4            6         ", row &# |
| T2 | C |  |             | full sample |  | reference | ✓ |  |  |  |  |  |  | ) $            ?  !! ,+     !' )!  D,     ) , row &# |
| T2 | T1 | C |             | full sample |  | main | ✓ |  |  |  | A 5>8 |  |  | ) $            ?  !! ,+     !' )!  D,     ) , row &# |

### Checks: 74 failing, 12 warnings

- **fail** `study.scale` quote_not_found: quote not found in the PDF text (p. 1): "The present study investigates whether exposure to LLM responses with higher randomness (i.e., higher 'temperature') imp"
- **fail** `study.research_design` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific... Participants were randomly assigned to one of th"
- **fail** `study.identification_strategy` quote_not_found: quote not found in the PDF text (p. 2): "Participants were randomly assigned to one of three conditions"
- **fail** `study.experimental_design` quote_not_found: quote not found in the PDF text (p. 2): "Participants were randomly assigned to one of three conditions"
- **fail** `study.unit_of_analysis` quote_not_found: quote not found in the PDF text (p. 2): "The final sample included 1,000 individuals"
- **fail** `study.data_source` quote_not_found: quote not found in the PDF text (p. 2): "The experiment was conducted on December 2023. We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `study.period_start_year` quote_not_found: quote not found in the PDF text (p. 2): "The experiment was conducted on December 2023."
- **fail** `study.period_end_year` quote_not_found: quote not found in the PDF text (p. 2): "The experiment was conducted on December 2023."
- **fail** `study.sample_size` quote_not_found: quote not found in the PDF text (p. 2): "The final sample included 1,000 individuals"
- **fail** `study.preregistered` quote_not_found: quote not found in the PDF text (p. 2): "The study and the experimental design, including all hypotheses, materials, and procedures, were pre-registered on AsPre"
- **fail** `study.preregistration_id` quote_not_found: quote not found in the PDF text (p. 2): "The study and the experimental design, including all hypotheses, materials, and procedures, were pre-registered on AsPre"
- **fail** `study.incentivized` quote_not_found: quote not found in the PDF text (p. 2): "Participants were paid a flat fee of £1.50 for their participation, which is equivalent to £9.00 per hour. There were no"
- **fail** `study.focus_topic` quote_not_found: quote not found in the PDF text (p. 1): "The present study investigates whether exposure to LLM responses with higher randomness (i.e., higher 'temperature') imp"
- **fail** `study.focus_dimension` quote_not_found: quote not found in the PDF text (p. 1): "The present study investigates whether exposure to LLM responses with higher randomness (i.e., higher 'temperature') imp"
- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 2): "The AUT (Task 1) requires participants to list as many unusual uses as possible for a common object (e.g., a brick)."
- **fail** `tasks[0].soc_major_group` quote_not_found: quote not found in the PDF text (p. 2): "The AUT (Task 1) requires participants to list as many unusual uses as possible for a common object (e.g., a brick)."
- **fail** `tasks[0].task_structure` quote_not_found: quote not found in the PDF text (p. 2): "Responses were scored on two main dimensions of creativity: fluency (the total number of valid uses generated) and origi"
- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `tasks[0].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "list as many unusual uses as possible for a common object (e.g., a brick)."
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 2): "list as many unusual uses as possible for a common object"
- **fail** `tasks[0].interdependence` quote_not_found: quote not found in the PDF text (p. 2): "fluency (the total number of valid uses generated)"
- **fail** `tasks[0].resources_context` quote_not_found: quote not found in the PDF text (p. 2): "list as many unusual uses as possible for a common object (e.g., a brick)."
- **fail** `tasks[0].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `tasks[0].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "Participants in the Control condition completed the tasks without any AI assistance."
- **fail** `tasks[0].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `tasks[0].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[0].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 2): "The LLM used was GPT-4 via the OpenAI API."
- **fail** `tasks[0].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "were provided with a set of AI-generated responses before completing the tasks to serve as inspiration."
- **fail** `tasks[0].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 2): "Participants in the LLM conditions (Low and High Temperature) were provided with a set of AI-generated responses before "
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "were provided with a set of AI-generated responses before completing the tasks"
- **fail** `tasks[0].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 2): "Participants were randomly assigned to one of three conditions: Control (N = 331), Low Temperature (N = 335), and High T"
- **fail** `tasks[1].task_label` quote_not_found: quote not found in the PDF text (p. 2): "The second task was a Creative Writing Task (CWT) where participants had to write a short story about a specific prompt"
- **fail** `tasks[1].soc_major_group` quote_not_found: quote not found in the PDF text (p. 2): "write a short story about a specific prompt"
- **fail** `tasks[1].task_structure` quote_not_found: quote not found in the PDF text (p. 2): "For the CWT, stories were rated by three independent human judges (blind to conditions) on creativity, narrative structu"
- **fail** `tasks[1].task_embodiment` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `tasks[1].knowledge_education` quote_not_found: quote not found in the PDF text (p. 2): "write a short story about a specific prompt"
- **fail** `tasks[1].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 2): "write a short story about a specific prompt ("A world where gravity reverses for one hour every day")"
- **fail** `tasks[1].interdependence` quote_not_found: quote not found in the PDF text (p. 2): "stories were rated by three independent human judges (blind to conditions) on creativity, narrative structure, and langu"
- **fail** `tasks[1].resources_context` quote_not_found: quote not found in the PDF text (p. 2): "write a short story about a specific prompt"
- **fail** `tasks[1].arms[0].sample_population` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[0].sample_population_type` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `tasks[1].arms[0].sample_expertise` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[0].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[0].countries` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[0].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "Participants in the Control condition completed the tasks without any AI assistance."
- **fail** `tasks[1].arms[1].sample_population` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[1].sample_population_type` quote_not_found: quote not found in the PDF text (p. 2): "We recruited N = 1,100 participants via the online platform Prolific"
- **fail** `tasks[1].arms[1].sample_expertise` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[1].sample_representativeness` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[1].countries` quote_not_found: quote not found in the PDF text (p. 2): "The sample consists of UK-based Prolific participants"
- **fail** `tasks[1].arms[1].ai_model` quote_not_found: quote not found in the PDF text (p. 2): "The LLM used was GPT-4 via the OpenAI API."
- **fail** `tasks[1].arms[1].ai_role` quote_not_found: quote not found in the PDF text (p. 2): "were provided with a set of AI-generated responses before completing the tasks to serve as inspiration."
- **fail** `tasks[1].arms[1].ai_use_required` quote_not_found: quote not found in the PDF text (p. 2): "Participants in the LLM conditions (Low and High Temperature) were provided with a set of AI-generated responses before "
- **fail** `tasks[1].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 2): "were provided with a set of AI-generated responses before completing the tasks"
- **fail** `tasks[1].arms[1].ai_measure` quote_not_found: quote not found in the PDF text (p. 2): "Participants were randomly assigned to one of three conditions: Control (N = 331), Low Temperature (N = 335), and High T"
- **fail** `tasks[0].results[1].stats` quote_not_found: quote not found in the PDF text (p. 4): "A AAF"
- **fail** `tasks[0].results[1].effect` quote_not_found: quote not found in the PDF text (p. 4): "A AAF"
- **fail** `tasks[0].results[5].stats` quote_not_found: quote not found in the PDF text (p. 4): "A A>C"
- **fail** `tasks[0].results[5].effect` quote_not_found: quote not found in the PDF text (p. 4): "A A>C"
- **fail** `tasks[0].results[9].stats` quote_not_found: quote not found in the PDF text (p. 4): "A ACB"
- **fail** `tasks[0].results[9].effect` quote_not_found: quote not found in the PDF text (p. 4): "A ACB"
- **fail** `tasks[1].results[1].stats` quote_not_found: quote not found in the PDF text (p. 5): "A AB>"
- **fail** `tasks[1].results[1].effect` quote_not_found: quote not found in the PDF text (p. 5): "A AB>"
- **fail** `tasks[1].results[3].stats` quote_not_found: quote not found in the PDF text (p. 5): "A AA>"
- **fail** `tasks[1].results[3].effect` quote_not_found: quote not found in the PDF text (p. 5): "A AA>"
- **fail** `tasks[1].results[5].stats` quote_not_found: quote not found in the PDF text (p. 5): "A A<A"
- **fail** `tasks[1].results[5].effect` quote_not_found: quote not found in the PDF text (p. 5): "A A<A"
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[0]` exhibit_row_unreferenced: row “.   "  /” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[4]` exhibit_row_unreferenced: row “+” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[6]` exhibit_row_unreferenced: row “       S "      ” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].rows[8]` exhibit_row_unreferenced: row “  S   ” of ) $           ?  !! ,+     !' )!  D,    ')  carries coefficients but no estimate cites it
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].header[5]` exhibit_column_unreferenced: column “          ” of ) $           ?  !! ,+     !' )!  D,    ')  is never cited although the panel is in use
- **warn** `exhibits[) $           ?  !! ,+     !' )!  D,    ') ].panels[0].header[6]` exhibit_column_unreferenced: column “” of ) $           ?  !! ,+     !' )!  D,    ')  is never cited although the panel is in use
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[0]` exhibit_row_unreferenced: row “.   "  /” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[4]` exhibit_row_unreferenced: row “+” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[6]` exhibit_row_unreferenced: row “       S "      ” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].rows[8]` exhibit_row_unreferenced: row “  S   ” of ) $            ?  !! ,+     !' )!  D,     )  carries coefficients but no estimate cites it
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].header[4]` exhibit_column_unreferenced: column “          ” of ) $            ?  !! ,+     !' )!  D,     )  is never cited although the panel is in use
- **warn** `exhibits[) $            ?  !! ,+     !' )!  D,     ) ].panels[0].header[5]` exhibit_column_unreferenced: column “” of ) $            ?  !! ,+     !' )!  D,     )  is never cited although the panel is in use
