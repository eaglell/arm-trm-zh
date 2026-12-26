##### ​J1.4.58 CrossTrigger

##### J1.4.58 CrossTrigger

<div>

    // CrossTrigger
    // ============
    type CrossTriggerOut of enumeration {CrossTriggerOut_DebugRequest, CrossTriggerOut_RestartRequest,
                                         CrossTriggerOut_IRQ, CrossTriggerOut_RSVD3,
                                         CrossTriggerOut_TraceExtIn0, CrossTriggerOut_TraceExtIn1,
                                         CrossTriggerOut_TraceExtIn2, CrossTriggerOut_TraceExtIn3};
    type CrossTriggerIn of enumeration {CrossTriggerIn_CrossHalt, CrossTriggerIn_PMUOverflow,
                                        CrossTriggerIn_SPESample, CrossTriggerIn_RSVD3,
                                        CrossTriggerIn_TraceExtOut0, CrossTriggerIn_TraceExtOut1,
                                        CrossTriggerIn_TraceExtOut2, CrossTriggerIn_TraceExtOut3,
                                        CrossTriggerIn_TRBEStop, CrossTriggerIn_TRBEMgmt,
                                        CrossTriggerIn_TRBEWrap};
    var CTIClaimTags : bits(32);

</div>
