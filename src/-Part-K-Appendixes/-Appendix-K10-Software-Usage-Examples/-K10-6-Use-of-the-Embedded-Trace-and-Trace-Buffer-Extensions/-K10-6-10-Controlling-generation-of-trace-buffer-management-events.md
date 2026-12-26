##### ​K10.6.10
Controlling generation of trace buffer management events

##### K10.6.10 Controlling generation of trace buffer management events

<div class="documents-inline-definition-list">

S <sub>NFQZJ</sub>  
<div id="nfqzj">

The TRBE does not include a direct capability to program the Trace Buffer Unit to generate a maintenance interrupt when the trace buffer reaches a programmed level below the Limit pointer, and continue collecting trace until either the interrupt is serviced or (possibly) the trace buffer fills (whichever comes first). This allows an almost lossless collection of trace.

However, the Trace Buffer Unit can be programmed to give similar behavior in one of the following ways:

1.  Using Wrap mode. At the start of a trace session, configure the Base pointer and Limit pointer for the trace buffer as normal, but set the trace buffer mode to Wrap mode the current write pointer to point part way through the trace buffer, such that the remaining space in the trace buffer is the watermark level. When the amount of trace collected reaches the watermark level, the current write pointer is wrapped and a trace buffer management event is generated, but trace continues to be collected. This approach has the following advantages and disadvantages:

    - The trace buffer management event is generated and the trace unit receives the TRB_WRAP event at the watermark level.

    - The oldest trace in the trace buffer will be lost if more trace is generated than fits in the trace buffer, because it is overwritten by newer trace. Note that some loss of trace is inevitable if more trace is generated than fits in the trace buffer.

    - The trace history does not start at the start of the trace buffer, and must be aligned by software.

2.  Use a *Trigger Event*. At the start of a trace session, configure the Base pointer and Limit pointer for the trace buffer as normal, and set the trace buffer mode to Fill mode and the current write pointer to the start of the trace buffer. Set the trigger mode to *IRQ on trigger*, the *Trigger Counter* to the watermark level, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-7-TRBSR-EL1--Trace-Buffer-Status-syndrome-Register--EL1-?lang=en#reg_aarch64_trbsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-7-TRBSR-EL1--Trace-Buffer-Status-syndrome-Register--EL1-?lang=en#reg_aarch64_trbsr_el1">TRBSR_EL1</a>.TRG to 1. When the amount of trace collected reaches the watermark level, a *Trigger Event* occurs and a trace buffer management event is generated, but trace continues to be collected. This approach has the following advantages and disadvantages:

    - The trace buffer management event is generated and the trace unit receives the TRB_TRIG event at the watermark level.

    - The newest trace in the trace buffer will be discarded if more trace is generated than fits in the trace buffer. To overwrite the oldest trace instead, set the trace buffer mode to Circular Buffer mode.

    - This method cannot be used if also searching for a *Detected Trigger* event from the trace unit.

    - The current write pointer does not have to be set to the start of the trace buffer. If the trace buffer already contains data that software does not want to be overwritten, the current write pointer can be set to point to after this data. In this case using Circular Buffer mode or *Stop on trigger* can also be used to control when *collection is stopped* and what data is overwritten.

</div>

</div>
