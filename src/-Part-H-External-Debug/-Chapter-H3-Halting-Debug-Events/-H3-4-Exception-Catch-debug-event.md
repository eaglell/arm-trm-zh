#### ​H3.4
Exception Catch debug event

#### H3.4 Exception Catch debug event

Exception Catch debug events:

- Are generated when the corresponding bit in the Exception Catch Control Register, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a>, is set to 1 on all entries to a given Exception level. This means:

  - Exceptions taken to the Exception level.

  - Exception returns to the Exception level.

  - It is <span class="small">IMPLEMENTATION DEFINED</span> whether a reset into an Exception level generates an Exception Catch debug event.

- Might be taken synchronously, after the exception or reset entry or the exception return has been processed by the PE.

- Ignore the Execution state of the target Exception level.

- Might be ignored if halting is prohibited.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-9-The-Armv8-8-architecture-extension?lang=en#feat_feat_debugv8p8">FEAT_Debugv8p8</a> is implemented, might be pended.

<!-- -->

The <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a> register contains fields that control when Exception Catch debug events are generated.

See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-6-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-implemented?lang=en#babhahee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-6-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-implemented?lang=en#babhahee">Controlling Exception Catch debug events when FEAT_Debugv8p2 is implemented</a> and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-7-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-not-implemented?lang=en#babejibg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-7-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-not-implemented?lang=en#babejibg">Controlling Exception Catch debug events when FEAT_Debugv8p2 is not implemented</a>.

For exception returns, the final Exception level of the exception return determines whether an Exception Catch debug event is generated. On an illegal exception return, an Exception Catch debug event is generated only if EDECCR is programmed to generate an Exception Catch debug event for an exception return to the current Exception level.
