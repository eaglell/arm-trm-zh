##### ​K10.6.1
Trace analyzer

##### K10.6.1 Trace analyzer

###### K10.6.1.1 Using Trace Info elements to start trace analysis

<div class="documents-inline-definition-list">

I <sub>WDKLF</sub>  
<div id="wdklf">

After the trace analyzer has located an Alignment Synchronization packet and synchronized with the trace byte stream, it must search for the following elements to begin to analyze the trace byte stream:

1.  A *Trace Info element*.

2.  A *Context element* and a *Target Address element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FCGKX</sub>  
<div id="fcgkx">

The trace unit might not generate a *Context element* and *Target Address element* immediately after it generates a *Trace Info element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BWQGD</sub>  
<div id="bwqgd">

If a *Cancel element* cancels a *Trace Info element* then the trace analyzer can still use the information from the discarded *Trace Info element*, but if the *Context element* and *Target Address element* are also discarded, then the trace analyzer must wait for the trace unit to generate a new *Context element* and *Target Address element*.

</div>

</div>

###### K10.6.1.2 Encountering Trace Info elements after trace analysis has started

<div class="documents-inline-definition-list">

I <sub>HTFNG</sub>  
<div id="htfng">

The trace unit might generate *Trace Info elements* periodically, as a result of trace protocol synchronization requests. This is useful if trace is stored in a circular buffer, because it provides multiple points where trace analysis can start.

After a trace analyzer observes the first *Trace Info element*, it can ignore subsequent *Trace Info elements* in the same trace session because the static trace programming cannot change and the speculation depth is updated by other element types during the trace session.

</div>

</div>

###### K10.6.1.3 Decompression information

<div class="documents-inline-definition-list">

I <sub>RGSRY</sub>  
<div id="rgsry">

To decompress a trace byte stream, the trace analyzer requires a number of values which differ between implementations. All the information required by the decompressor to analyze the trace byte stream is provided in the TRCIDR0 to TRCIDR13 registers.

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-1-Trace-analyzer?lang=en#tbl_mdtbl_decompressorids" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-1-Trace-analyzer?lang=en#tbl_mdtbl_decompressorids">Table K10-1</a> lists the static variables required by the decompressing stages and the fields that provide this information.

<div>

| Variable                        | ID Field         | Stage |
|---------------------------------|------------------|-------|
| Commit Mode                     | TRCIDR0.COMMOPT  | 1     |
| Virtual context identifier size | TRCIDR2.VMIDSIZE | 1     |
| Maximum speculation depth       | TRCIDR8.MAXSPEC  | 1     |
| WFx Instructions                | TRCIDR2.WFXMODE  | 3     |

Table K10-1 Static trace unit information

</div>

</div>

</div>
