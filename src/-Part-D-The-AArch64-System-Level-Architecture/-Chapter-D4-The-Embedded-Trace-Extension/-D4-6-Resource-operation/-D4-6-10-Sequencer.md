##### ​D4.6.10
Sequencer

##### D4.6.10 Sequencer

<div class="documents-inline-definition-list">

I <sub>BGGRG</sub>  
<div id="bggrg">

An ETE trace unit can contain a Sequencer state machine that has four states.

<div id="fig_mdfig_sequencer_state_machine" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-28 Sequencer state machine</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b10c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b10c" alt="Sequencer state machine" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PTVBH</sub>  
<div id="ptvbh">

TRCIDR5.NUMSEQSTATE indicates whether the state machine is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QYNJH</sub>  
<div id="qynjh">

If the Sequencer state machine is implemented, it has four states, numbered 0 to 3.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TQWHX</sub>  
<div id="tqwhx">

When the trace unit leaves the Disabled state, the Sequencer state machine starts in the state programmed in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr">TRCSEQSTR</a>.STATE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SYCBV</sub>  
<div id="sycbv">

The Sequencer can be connected to resource events, so that the Sequencer transitions from one state to another when certain resource events occur. The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-55-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_aarch64_trcseqevrn" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-55-TRCSEQEVR-n---Trace-Sequencer-State-Transition-Control-Register--n---n---0---2?lang=en#reg_aarch64_trcseqevrn">TRCSEQEVR&lt;n&gt;</a> registers can be used to specify which resource events cause the state machine to transition.

Each register can be used to specify the following:

- A resource event that causes the state machine to progress to the next state.

- A resource event that causes the state machine to transition backwards to the previous state.

Different resource events can be chosen to cause the Sequencer to transition between different states. For example, a particular resource event might cause an F0 transition from state 0 to state 1 on one processor clock cycle, whereas a different resource event might cause an F1 transition from state 1 to state 2 on the next processor clock cycle. A third independent resource event might cause a B1 transition backwards from state 2 to state 1 on the third clock cycle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NPVRQ</sub>  
<div id="npvrq">

The trace unit prioritizes forward transitions over backward transitions in the Sequencer state machine. That is, when two resource events occur that result in a forward transition conflicting with a backward transition in the same processor clock cycle, the trace unit gives priority to the forward transition and ignores the backward transition.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QNFJZ</sub>  
<div id="qnfjz">

The Sequencer can progress through multiple states in a single processor clock cycle. For example, if the Sequencer is in state 0 and the resource events that cause an F0 and F1 transition to take place both become active in one clock cycle, then the Sequencer progresses from state 0 to state 2.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DMZGJ</sub>  
<div id="dmzgj">

The Sequencer can be reset to state 0 from any other state. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-56-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_aarch64_trcseqrstevr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-56-TRCSEQRSTEVR--Trace-Sequencer-Reset-Control-Register?lang=en#reg_aarch64_trcseqrstevr">TRCSEQRSTEVR</a> can be used to specify a resource event to reset the Sequencer.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HQBBF</sub>  
<div id="hqbbf">

When a resource event that causes an RST transition occurs, the Sequencer finishes the clock cycle in state 0 and does not progress to another state until the next clock cycle.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KVSXC</sub>  
<div id="kvsxc">

The trace unit prioritizes RST transitions over all other transitions. That is, when a resource event that causes an RST transition is active in the same clock cycle as resource events that cause other transitions, the trace unit gives priority to the RST transition and ignores all other transitions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JDPYL</sub>  
<div id="jdpyl">

The following table defines all of the possible state transitions.

<div>

|      | To                                      |                                   |                        |              |
|------|-----------------------------------------|-----------------------------------|------------------------|--------------|
| From | 0                                       | 1                                 | 2                      | 3            |
| 0    | RST \| !F0                              | F0 & !F1                          | F0 & F1 & !F2          | F0 & F1 & F2 |
| 1    | RST \| (B0 & !F1 & !F0)                 | (!B0 \| F0) & !F1                 | F1 & !F2               | F1 & F2      |
| 2    | RST \| (B0 & B1 & !F2 & !F1 & !F0)      | B1 & (!B0 \| F0) & !F1 & !F2      | (!B1 \| F1) & !F2      | F2           |
| 3    | RST \| (B0 & B1 & B2 & !F2 & !F1 & !F0) | B2 & B1 & (!B0 \| F0) & !F2 & !F1 | B2 & (!B1 \| F1) & !F2 | !B2 \| F2    |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YQZGV</sub>  
<div id="yqzgv">

If multiple resource events that cause transitions become active in one processor clock cycle, there is no guarantee that the order of these resource events becoming active is observed. For example, you might program:

- F0 to be active on an instruction Address Comparator at address `0x1000`.

- F1 to be active on an instruction Address Comparator at address `0x1004`.

If the instruction at `0x1000` and the instruction at `0x1004` are executed in the same processor clock cycle, then the transition from state 0 to state 2 occurs regardless of the program order of the two instructions.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VDTDP</sub>  
<div id="vdtdp">

When the Sequencer state is changed by anything other than a direct write to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr">TRCSEQSTR</a>, the trace unit considers the change to be an indirect write to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-57-TRCSEQSTR--Trace-Sequencer-State-Register?lang=en#reg_aarch64_trcseqstr">TRCSEQSTR</a>.STATE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WYFZH</sub>  
<div id="wyfzh">

The ETE architecture provides each Sequencer state as a resource, so that states can be used to trigger other resource events in the trace unit.

<div id="fig_mdfig_sequencer_operation" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-29 Sequencer operation</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2f5?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2f5" alt="Sequencer operation" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HQHFT</sub>  
<div id="hqhft">

When the Sequencer progresses through multiple states in a single processor clock cycle, for each state that it passes through, the resource state that the Sequencer triggers is active for that cycle.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DCFMF</sub>  
<div id="dcfmf">

For example, if the Sequencer is in state 0, and in one processor clock cycle it moves to state 3, then the resource events that state 1 and state 2 are connected to must be active for that clock cycle. The same rule applies if the Sequencer is transitioning backwards, so that if it is in state 3, and in one processor clock cycle B2 and B1 cause it move to state 1, then the resource event that state 2 is connected to must be active for that clock cycle.

The exception to this is when an RST transition causes the Sequencer to return to state 0. For example, if the Sequencer is in state 3, and in one processor clock cycle it moves to state 0, then the resource events that state 2 and stage 1 are connected to must not become active.

<div id="fig_mdfig_example_state_transitions" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-30 Example of State Transitions</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899b1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899b1" alt="Example of State Transitions" />

</div>

</div>

</div>

###### D4.6.10.1 Pseudocode

**D4.6.10.1.1 EvalSequencer()**

    // The sequencer state resources
    var SequencerState : array[[4]] of boolean;

    // EvalSequencer()
    // ===============

    func EvalSequencer()
    begin
        var rst : boolean;
        var txn0 : array [[4]] of boolean;
        var txn1 : array [[4]] of boolean;
        var txn2 : array [[4]] of boolean;
        var txn3 : array [[4]] of boolean;

        (rst, txn0, txn1, txn2, txn3) = SequencerTransitions();
        // Sequencer State resources
        SequencerState[[0]] = FALSE;
        SequencerState[[1]] = FALSE;
        SequencerState[[2]] = FALSE;
        SequencerState[[3]] = FALSE;

        SequencerResource(rst, txn0, txn1, txn2, txn3);
        SequencerNextState(rst, txn0, txn1, txn2, txn3);
    end;

**D4.6.10.1.2 SequencerTransitions()**

    // SequencerTransitions()
    // ======================

    func SequencerTransitions() => ( boolean,
                                     array [[4]] of boolean,
                                     array [[4]] of boolean,
                                     array [[4]] of boolean,
                                     array [[4]] of boolean)
    begin
        let F0 : boolean = IsEventActive(TRCSEQEVR0().F_SEL, TRCSEQEVR0().F_TYPE);
        let B0 : boolean = IsEventActive(TRCSEQEVR0().B_SEL, TRCSEQEVR0().B_TYPE);

        let F1 : boolean = IsEventActive(TRCSEQEVR1().F_SEL, TRCSEQEVR1().F_TYPE);
        let B1 : boolean = IsEventActive(TRCSEQEVR1().B_SEL, TRCSEQEVR1().B_TYPE);

        let F2 : boolean = IsEventActive(TRCSEQEVR2().F_SEL, TRCSEQEVR2().F_TYPE);
        let B2 : boolean = IsEventActive(TRCSEQEVR2().B_SEL, TRCSEQEVR2().B_TYPE);

        let rst : boolean = IsEventActive(TRCSEQRSTEVR().RST_SEL, TRCSEQRSTEVR().RST_TYPE);

        var txn0 : array [[4]] of boolean;
        var txn1 : array [[4]] of boolean;
        var txn2 : array [[4]] of boolean;
        var txn3 : array [[4]] of boolean;

        txn0[[1]] = F0 && !F1;
        txn0[[2]] = F0 &&  F1 && !F2;
        txn0[[3]] = F0 &&  F1 &&  F2;

        txn1[[0]] =   B0 && !F0  && !F1;
        txn1[[1]] = (!B0 ||  F0) && !F1;
        txn1[[2]] =                  F1 && !F2;
        txn1[[3]] =                  F1 &&  F2;

        txn2[[0]] =   B0 && !F0  &&  B1 && !F1  && !F2;
        txn2[[1]] = (!B0 ||  F0) &&  B1 && !F1  && !F2;
        txn2[[2]] =                (!B1 ||  F1) && !F2;
        txn2[[3]] =                                 F2;

        txn3[[0]] =   B0 && !F0  &&  B1 && !F1  && B2 && !F2;
        txn3[[1]] = (!B0 ||  F0) &&  B1 && !F1  && B2 && !F2;
        txn3[[2]] =                (!B1 ||  F1) && B2 && !F2;
        txn3[[3]] =                              (!B2 ||  F2);

        return (rst, txn0, txn1, txn2, txn3);
    end;

**D4.6.10.1.3 SequencerResource()**

    // SequencerResource()
    // ===================

    func SequencerResource(rst : boolean,
                           txn0 : array [[4]] of boolean,
                           txn1 : array [[4]] of boolean,
                           txn2 : array [[4]] of boolean,
                           txn3 : array [[4]] of boolean)
    begin
        case TRCSEQSTR().STATE of
            when '00' => SequencerState[[0]] = TRUE;
            when '01' => SequencerState[[1]] = TRUE;
            when '10' => SequencerState[[2]] = TRUE;
            when '11' => SequencerState[[3]] = TRUE;
        end;

        // If the state machine passes through several states in one iteration then
        // set the SequencerState as appropriate.
        if !rst then
            case TRCSEQSTR().STATE of
                when '00' =>
                    if txn0[[2]] then
                        SequencerState[[1]] = TRUE;
                    end;
                    if txn0[[3]] then
                        SequencerState[[1]] = TRUE;
                        SequencerState[[2]] = TRUE;
                    end;
                when '01' =>
                    if txn1[[3]] then
                        SequencerState[[1]] = TRUE;
                        SequencerState[[2]] = TRUE;
                    end;
                when '10' =>
                    if txn2[[0]] then
                        SequencerState[[1]] = TRUE;
                    end;
                when '11' =>
                    if txn3[[0]] then
                        SequencerState[[1]] = TRUE;
                        SequencerState[[2]] = TRUE;
                    end;
                    if txn3[[1]] then
                        SequencerState[[2]] = TRUE;
                    end;
            end;
        end;
    end;

**D4.6.10.1.4 SequencerNextState()**

    // SequencerNextState()
    // ====================

    func SequencerNextState(rst : boolean,
                            txn0 : array [[4]] of boolean,
                            txn1 : array [[4]] of boolean,
                            txn2 : array [[4]] of boolean,
                            txn3 : array [[4]] of boolean)
    begin
        if rst then
            TRCSEQSTR().STATE = '00';
        else
            case TRCSEQSTR().STATE of
                when '00' =>
                    if txn0[[1]] then
                        TRCSEQSTR().STATE = '01';
                    end;
                    if txn0[[2]] then
                        TRCSEQSTR().STATE = '10';
                    end;
                    if txn0[[3]] then
                        TRCSEQSTR().STATE = '11';
                    end;
                when '01' =>
                    if txn1[[0]] then
                        TRCSEQSTR().STATE = '00';
                    end;
                    if txn1[[1]] then
                        TRCSEQSTR().STATE = '01';
                    end;
                    if txn1[[2]] then
                        TRCSEQSTR().STATE = '10';
                    end;
                    if txn1[[3]] then
                        TRCSEQSTR().STATE = '11';
                    end;
                when '10' =>
                    if txn2[[0]] then
                        TRCSEQSTR().STATE = '00';
                    end;
                    if txn2[[1]] then
                        TRCSEQSTR().STATE = '01';
                    end;
                    if txn2[[2]] then
                        TRCSEQSTR().STATE = '10';
                    end;
                    if txn2[[3]] then
                        TRCSEQSTR().STATE = '11';
                    end;
                when '11' =>
                    if txn3[[0]] then
                        TRCSEQSTR().STATE = '00';
                    end;
                    if txn3[[1]] then
                        TRCSEQSTR().STATE = '01';
                    end;
                    if txn3[[2]] then
                        TRCSEQSTR().STATE = '10';
                    end;
                    if txn3[[3]] then
                        TRCSEQSTR().STATE = '11';
                    end;
            end;
        end;
    end;
