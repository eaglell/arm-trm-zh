##### ​K5.1.1 EDBGRQ and DBGACK

##### K5.1.1 EDBGRQ and DBGACK

**EDBGRQ** is an <span class="small">IMPLEMENTATION DEFINED</span> means of generating the External Debug Request debug event described in <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H3-Halting-Debug-Events/-H3-5-External-Debug-Request-debug-event?lang=en#babgjjbd">External Debug Request debug event</a>.

The PE asserts **DBGACK** when the PE is in Debug state. The PE might also include variants of this signal:

**DBGTRIGGER**  
Asserted by the PE when it commits to entering Debug state.

**DBGCPUDONE**  
Asserted by the PE when it has completed all Non-debug state memory accesses and Debug state entry is complete. **DBGCPUDONE** indicates that memory accesses issued by the PE result from operations originating from debugger commands.

In previous architecture versions, these signals provide an interface between the PE and cross-trigger logic. In Armv8, the architectural Cross-Trigger Interface provides this functionality for external debuggers.
