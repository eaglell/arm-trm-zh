##### ​D4.6.9
Counters

##### D4.6.9 Counters

<div class="documents-inline-definition-list">

I <sub>NCCBM</sub>  
<div id="nccbm">

The Counters that are employed by the ETE architecture are all decrement counters.

The ETE architecture enables a trace unit to connect Counter outputs to resource events, so that a Counter at zero state can be used as a resource to activate a resource event. For example, a Counter at zero state might be used to assert an External Output or to make ViewInst active.

An ETE trace unit provides up to four 16-bit Counters. TRCIDR5.NUMCNTR indicates how many Counters are implemented. For each Counter, the following can be specified:

- The initial counter value. This can be programmed using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn">TRCCNTVR&lt;n&gt;</a>.

- The reload value. This can be programmed using <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-23-TRCCNTRLDVR-n---Trace-Counter-Reload-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntrldvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-23-TRCCNTRLDVR-n---Trace-Counter-Reload-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntrldvrn">TRCCNTRLDVR&lt;n&gt;</a>.

- The resource event that causes the Counter to reload with the reload value. This resource event is called RLDEVENT. In addition, if required, the Counter can be programmed so that it automatically reloads whenever it reaches zero.

- The resource event that enables the Counter to decrement. This resource event is called CNTEVENT. The Counter decrements whenever CNTEVENT is active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RBMQM</sub>  
<div id="rbmqm">

The processor clock clocks the Counters in the trace unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PZQGV</sub>  
<div id="pzqgv">

While the PE is stalled, the Counters continue to count.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FHFMP</sub>  
<div id="fhfmp">

While the resources are in the Paused state, the Counters do not count.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LFVYH</sub>  
<div id="lfvyh">

When a Counter value is changed by anything other than a direct write to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn">TRCCNTVR&lt;n&gt;</a>, the trace unit considers the change to be an indirect write to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-24-TRCCNTVR-n---Trace-Counter-Value-Register--n---n---0---3?lang=en#reg_aarch64_trccntvrn">TRCCNTVR&lt;n&gt;</a>.VALUE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MLDXC</sub>  
<div id="mldxc">

Each Counter operates in one of the two following possible modes:

- Normal mode.

- Self-reload mode.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SBQPN</sub>  
<div id="sbqpn">

While the Counter is in Normal mode, when the Counter reaches zero, the Counter remains at zero until the reload resource event, RLDEVENT, occurs.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HYLGG</sub>  
<div id="hylgg">

While the Counter is in Normal mode, the Counter-at-zero resource is active for the whole of the time that the Counter is at zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YLYPH</sub>  
<div id="ylyph">

While the Counter is in Self-reload mode, when the Counter reaches zero, when the decrement resource event is next active, the trace unit reloads the Counter with the reload value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VGJNL</sub>  
<div id="vgjnl">

While the Counter is in Self-reload mode, when the Counter value is zero, the decrement resource event is active and the reload resource event is not active, the Counter-at-zero resource is active for one cycle.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KTRXV</sub>  
<div id="ktrxv">

The following examples show various operating scenarios for a single Counter. Each Counter is programmed with a reload value of `0x3`.

<div id="fig_mdfig_counteroperation1" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-22 Counter Example 1, Normal mode</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d09?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d09" alt="Counter Example 1, Normal mode" />

</div>

<div id="fig_mdfig_counteroperation2" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-23 Counter Example 2, Normal mode</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a41f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a41f" alt="Counter Example 2, Normal mode" />

</div>

<div id="fig_mdfig_counteroperation3" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-24 Counter Example 3, Self-reload mode</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a930?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a930" alt="Counter Example 3, Self-reload mode" />

</div>

<div id="fig_mdfig_counteroperation4" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-25 Counter Example 4, Self-reload mode</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b254?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b254" alt="Counter Example 4, Self-reload mode" />

</div>

<div id="fig_mdfig_counteroperation5" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-26 Counter Example 5, Self-reload mode</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a987?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a987" alt="Counter Example 5, Self-reload mode" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KXLKC</sub>  
<div id="kxlkc">

While the decrement resource event is inactive, the Counters do not decrement.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DDCDK</sub>  
<div id="ddcdk">

The trace unit prioritizes the reload resource event over the count decrement resource event.

</div>

</div>

###### D4.6.9.1 Counter Operation in Normal mode

<div class="documents-inline-definition-list">

I <sub>BRLYH</sub>  
<div id="brlyh">

This table describes the counter operation in Normal mode.

<div>

| RLDEVENT | dec_action | Counter value | Action    | Resource Active | Notes                                                           |
|----------|------------|---------------|-----------|-----------------|-----------------------------------------------------------------|
| Inactive | x          | 0             | Stable    | Yes             | Resource is active while Counter is at zero and remains at zero |
| Inactive | 0          | \> 0          | Stable    | No              | No activity                                                     |
| Inactive | 1          | \> 0          | Decrement | No              | Decrement when not zero                                         |
| Active   | x          | 0             | Reload    | Yes             | Reload, but resource is active because Counter is at zero       |
| Active   | x          | \> 0          | Reload    | No              | Reload                                                          |

</div>

</div>

</div>

###### D4.6.9.2 Counter Operation in Self-reload mode

<div class="documents-inline-definition-list">

I <sub>SHWBT</sub>  
<div id="shwbt">

This table describes the counter operation in Self-reload mode:

<div>

<table>
<thead>
<tr class="header">
<th>RLDEVENT</th>
<th>dec_action</th>
<th>Counter value</th>
<th>Action</th>
<th>Resource Active</th>
<th>Notes</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Inactive</td>
<td>0</td>
<td>x</td>
<td>Stable</td>
<td>No</td>
<td>No activity, resource is not active even if the Counter is at zero</td>
</tr>
<tr class="even">
<td>Inactive</td>
<td>1</td>
<td>0</td>
<td>Reload</td>
<td>Yes</td>
<td><p>Reload because dec_action is active and the Counter is at zero,</p>
<p>resource is active only in this cycle</p></td>
</tr>
<tr class="odd">
<td>Inactive</td>
<td>1</td>
<td>&gt; 0</td>
<td>Decrement</td>
<td>No</td>
<td>Decrement when not zero</td>
</tr>
<tr class="even">
<td>Active</td>
<td>x</td>
<td>x</td>
<td>Reload</td>
<td>No</td>
<td>Reload regardless of decrement action and the value of the Counter, resource is never active</td>
</tr>
</tbody>
</table>

</div>

</div>

</div>

###### D4.6.9.3 Forming a larger Counter from two separate Counters

<div class="documents-inline-definition-list">

I <sub>TYLSH</sub>  
<div id="tylsh">

Some Counters can be chained together to form a larger counter, so that every time one Counter reloads, another Counter decrements.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MMDRW</sub>  
<div id="mmdrw">

The following example shows an operating scenario for 2 Counters chained together. Counter 0 is programmed with a reload value of `0x2`.

<div id="fig_mdfig_chaincounteroperation1" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-27 Chained Counter Example 1</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aac5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aac5" alt="Chained Counter Example 1" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WPWQD</sub>  
<div id="wpwqd">

Only certain Counters can be programmed to be chained together, as follows:

- Counter 1 can be programmed to decrement when Counter 0 reloads.

- Counter 3 can be programmed to decrement when Counter 2 reloads.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHZFW</sub>  
<div id="qhzfw">

The decrement resource event for the higher Counter n is active when either of the following occurs:

- The lower Counter reloads due to one of the following:

  - The reload resource event that is selected by TRCCNTCTLR\<n-1\>.RLDEVENT.

  - The Self-reload mechanism that is controlled by TRCCNTCTLR\<n-1\>.RLDSELF.

- The decrement resource event that is selected by TRCCNTCTLR\<n\>.CNTEVENT is active.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BDPDN</sub>  
<div id="bdpdn">

While two Counters are chained together to form a larger counter, the larger counter appears as a 32-bit counter without any tearing of the values between the two Counters.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FTDHL</sub>  
<div id="ftdhl">

For example, if Counter 0 is in Self-reload mode and has a value of `0x0000` and a reload value of `0xFFFF`, and Counter 1 is in Normal mode and has a value of `0x1234`, then when a decrement resource event occurs on Counter 0, Counter 0 reloads to `0xFFFF`. The reload of Counter 0 causes Counter 1 to decrement, resulting in a value of `0x1233`. Therefore the sequence on the Counters on consecutive cycles is `0x1234_0000` and `0x1233_FFFF`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BCMGM</sub>  
<div id="bcmgm">

For Counters 1 and 3, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-22-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_aarch64_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-22-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_aarch64_trccntctlrn">TRCCNTCTLR&lt;n&gt;</a>.CNTCHAIN is an RW field that determines whether the Counter is chained. For Counters 0 and 2, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-22-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_aarch64_trccntctlrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-22-TRCCNTCTLR-n---Trace-Counter-Control-Register--n---n---0---3?lang=en#reg_aarch64_trccntctlrn">TRCCNTCTLR&lt;n&gt;</a>.CNTCHAIN is <span class="small">RES0</span>.

> #### Note
>
> The CounterAtZero resource might not be asserted at the same time that the Counter is at zero. For example, this could happen if the trace unit implementation pipelines some logic.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KJSDV</sub>  
<div id="kjsdv">

The CounterAtZero resource might not be asserted at the same time that the Counter is at zero. For example, this could happen if the trace unit implementation pipelines some logic.

</div>

</div>

###### D4.6.9.4 Pseudocode

**D4.6.9.4.1 EvalAllCounters()**

    // The counter-at-zero resources
    var CounterAtZero : array[[4]] of boolean;

    //
    // EvalAllCounters() is called each clock cycle
    //

    func EvalAllCounters()
    begin
        var reload : array[[4]] of boolean;
        for i = 0 to UInt(TRCIDR5().NUMCNTR) - 1 do
            if (i == 1) || (i == 3) then
                reload[[i]] = EvalCounter(i, reload[[i-1]]);
            else
                reload[[i]] = EvalCounter(i, FALSE);
            end;
        end;
        return;
    end;

    //
    // EvalCounter() is called for each counter
    //

    func EvalCounter(index : integer, lower_reloads : boolean) => boolean
    begin
        var dec_action : boolean;
        var resource_active : boolean;
        var reload : boolean;
        var decrement : boolean;

        // A dec_action signal is constructed which indicates whether the counter
        // decrements. This is based on TRCCNTCTLR(n).CNTEVENT and, for counters
        // which support chaining, on TRCCNTCTLR(n).CNTCHAIN and on whether or not
        // the lower counter is reloading.
        dec_action = (IsEventActive(TRCCNTCTLR(index).CNTEVENT) ||
                      ((TRCCNTCTLR(index).CNTCHAIN == '1') && lower_reloads));

        // The counter-at-zero resource is active if the counter is
        // currently at zero and is either in Normal mode or in
        // Self-Reload mode and dec_action is active and the reload
        // event is not active.
        resource_active = ((TRCCNTVR(index).VALUE == Zeros{16}) &&
                           ((TRCCNTCTLR(index).RLDSELF=='0') ||
                            (dec_action && !IsEventActive(TRCCNTCTLR(index).RLDEVENT))));

        // The counter reloads if the reload event is active or the self-reload
        // mechanism causes a reload.
        reload = (IsEventActive(TRCCNTCTLR(index).RLDEVENT) ||
                  ((TRCCNTCTLR(index).RLDSELF == '1') &&
                    dec_action && TRCCNTVR(index).VALUE == Zeros{16}));

        // The counter only decrements if it is nonzero and does not reload and
        // dec_action is active.
        decrement = !reload && (TRCCNTVR(index).VALUE != Zeros{16}) && dec_action;

        // Determine the next value of the counter
        if reload then
            TRCCNTVR(index).VALUE = TRCCNTRLDVR(index).VALUE;
        elsif decrement then
            TRCCNTVR(index).VALUE = (UInt(TRCCNTVR(index).VALUE) - 1)[15:0];
        else
            TRCCNTVR(index).VALUE = TRCCNTVR(index).VALUE;
        end;

        CounterAtZero[[index]] = resource_active;
        return reload;
    end;
