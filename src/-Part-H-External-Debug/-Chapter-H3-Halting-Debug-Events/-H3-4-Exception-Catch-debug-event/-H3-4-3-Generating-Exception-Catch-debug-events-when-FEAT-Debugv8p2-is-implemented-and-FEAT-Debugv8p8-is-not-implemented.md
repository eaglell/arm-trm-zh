##### ​H3.4.3 Generating Exception Catch debug
events when FEAT_Debugv8p2 is implemented and FEAT_Debugv8p8 is not
implemented

##### H3.4.3 Generating Exception Catch debug events when FEAT_Debugv8p2 is implemented and FEAT_Debugv8p8 is not implemented

Exception Catch debug events are generated as described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-2-Generating-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-not-implemented?lang=en#babbjbcaa0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-4-Exception-Catch-debug-event/-H3-4-2-Generating-Exception-Catch-debug-events-when-FEAT-Debugv8p2-is-not-implemented?lang=en#babbjbcaa0">Generating Exception Catch debug events when FEAT_Debugv8p2 is not implemented</a>, except:

- An Exception Catch debug event is generated only on exception entry or return.

- When an Exception Catch debug event is generated after exception entry and halting is allowed at the target of the exception, the PE halts and enters Debug state before any other asynchronous exception or debug event.
