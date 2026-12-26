##### ​H3.4.7 Controlling Exception Catch debug
events when FEAT_Debugv8p2 is not implemented

##### H3.4.7 Controlling Exception Catch debug events when FEAT_Debugv8p2 is not implemented

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_debugv8p2">FEAT_Debugv8p2</a> is not implemented and <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-3-The-Armv9-2-architecture-extension?lang=en#feat_feat_rme">FEAT_RME</a> is not implemented, all Exception Catch debug events are enabled by a combination of the fields NSE and SE in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-27-EDECCR--External-Debug-Exception-Catch-Control-Register?lang=en#reg_ext_edeccr">EDECCR</a>, as shown in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-7-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-not-implemented?lang=en#tbl_beijcjcd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-7-Controlling-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-not-implemented?lang=en#tbl_beijcjcd">Table H3-8</a>.

<div>

| (N)SE\<n\> | Behavior on exception taken to ELn, return to ELn, and if resets are Exception Catch debug events, reset into ELn |
|------------|-------------------------------------------------------------------------------------------------------------------|
| 0          | No action.                                                                                                        |
| 1          | Halt if allowed.                                                                                                  |

Table H3-8 Summary of Exception Catch debug event control when FEAT_Debugv8p2 and FEAT_RME are not implemented

</div>
