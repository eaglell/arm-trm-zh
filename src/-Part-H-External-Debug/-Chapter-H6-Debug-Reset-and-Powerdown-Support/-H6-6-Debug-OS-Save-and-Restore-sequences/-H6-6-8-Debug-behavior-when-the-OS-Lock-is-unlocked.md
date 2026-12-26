##### ​H6.6.8 Debug behavior when the OS Lock is
unlocked

##### H6.6.8 Debug behavior when the OS Lock is unlocked

When the OS Lock is unlocked, the PE sets <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-29-EDESR--External-Debug-Event-Status-Register?lang=en#reg_ext_edesr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-29-EDESR--External-Debug-Event-Status-Register?lang=en#reg_ext_edesr">EDESR</a>.OSUC to 1 if the OS Unlock Catch debug event is enabled and the PE is in Non-debug state, meaning the OS Unlock Catch debug event becomes pending. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-6-OS-Unlock-Catch-debug-event?lang=en#babcchic" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-6-OS-Unlock-Catch-debug-event?lang=en#babcchic">OS Unlock Catch debug event</a>.
