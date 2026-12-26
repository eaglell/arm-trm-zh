#### ​H2.2 Halting the PE on debug events

#### H2.2 Halting the PE on debug events

For details of debug events, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-1-Introduction-to-Halting-debug-events?lang=en#babdcjgd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-1-Introduction-to-Halting-debug-events?lang=en#babdcjgd">Introduction to Halting debug events</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-3-Breakpoint-and-Watchpoint-debug-events?lang=en#babjijfb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-3-Breakpoint-and-Watchpoint-debug-events?lang=en#babjijfb">Breakpoint and Watchpoint debug events</a>.

On a debug event, the PE must do one of the following:

- Enter Debug state.

- Pend the debug event.

- Generate a debug exception.

- Ignore the debug event.

This behavior depends on both:

- Whether halting is allowed by the current state of the debug authentication interface. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-1-Halting-allowed-and-halting-prohibited?lang=en#babiiffc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-1-Halting-allowed-and-halting-prohibited?lang=en#babiiffc">Halting allowed and halting prohibited</a>.

- The type of debug event and the programming of the debug control registers.

  - See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-2-Halting-debug-events?lang=en#babiidde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-2-Halting-debug-events?lang=en#babiidde">Halting debug events</a> for all Halting debug events.

  - See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-3-Breakpoint-and-Watchpoint-debug-events?lang=en#babjijfb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-3-Breakpoint-and-Watchpoint-debug-events?lang=en#babjijfb">Breakpoint and Watchpoint debug events</a> for Breakpoint and Watchpoint debug events.

See also <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-4-Other-debug-exceptions?lang=en#babgjeei" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H2-Debug-State/-H2-2-Halting-the-PE-on-debug-events/-H2-2-4-Other-debug-exceptions?lang=en#babgjeei">Other debug exceptions</a>.

This means that behavior can be <span class="small">CONSTRAINED UNPREDICTABLE</span> if the conditions change. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-9-Synchronization-and-Halting-debug-events?lang=en#babgeeca" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-9-Synchronization-and-Halting-debug-events?lang=en#babgeeca">Synchronization and Halting debug events</a>.

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-1-Introduction-to-Halting-debug-events?lang=en#tbl_babccfbg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-1-Introduction-to-Halting-debug-events?lang=en#tbl_babccfbg">Table H3-1</a> summarizes the possible outcomes of each type of debug event.
