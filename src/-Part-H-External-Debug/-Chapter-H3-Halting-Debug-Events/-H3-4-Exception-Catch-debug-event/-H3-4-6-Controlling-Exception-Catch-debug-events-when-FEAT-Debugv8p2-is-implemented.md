##### ​H3.4.6 Controlling Exception Catch debug
events when FEAT_Debugv8p2 is implemented

##### H3.4.6 Controlling Exception Catch debug events when FEAT_Debugv8p2 is implemented

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2">FEAT_Debugv8p2</a> is implemented and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, the fields <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a>.{NSR, SR, NSE, SE} control generation of Exception Catch debug events:

- On exception entry but not on exception return.

- On exception return but not on exception entry.

- On exception entry and exception return.

Exception entry, reset and exception return Exception Catch debug events are enabled as shown in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-6-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-implemented?lang=en#tbl_babgegdif4" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-6-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-implemented?lang=en#tbl_babgegdif4">Table H3-7</a>.

<div>

| (N)SR\<n\> | (N)SE\<n\> | Behavior on exception return to ELn | Behavior on exception taken to ELn, and if resets are Exception Catch debug events, reset into ELn |
|------------|------------|-------------------------------------|----------------------------------------------------------------------------------------------------|
| 0          | 0          | No action.                          | No action.                                                                                         |
| 0          | 1          | Halt if allowed.                    | Halt if allowed.                                                                                   |
| 1          | 0          | Halt if allowed.                    | No action.                                                                                         |
| 1          | 1          | No action.                          | Halt if allowed.                                                                                   |

Table H3-7 Summary of Exception Catch debug event control when FEAT_Debugv8p2 is implemented and FEAT_RME is not implemented

</div>
