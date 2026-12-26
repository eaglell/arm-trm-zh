##### ​K10.6.3 Stage 2, speculation
resolution

##### K10.6.3 Stage 2, speculation resolution

<div class="documents-inline-definition-list">

I <sub>KRXLC</sub>  
<div id="krxlc">

The resolution stage operates on the Elements in turn. The Elements are buffered until their resolution is determined.

</div>

</div>

###### K10.6.3.1 Emit

**K10.6.3.1.1 Emit()**

    // Emit()
    // ======
    func Emit(e_in : Element)
    begin
        var e : Element;
        e = e_in;
        e.committed = FALSE;
        case e.kind of
            when ElementType_TraceInfo => ProcessTraceInfo(e);

            // Speculation Support
            when ElementType_Cancel  => ProcessCancel(e);
            when ElementType_Commit  => ProcessCommit(e);
            when ElementType_Discard => ProcessDiscard(e);

            // Others
            otherwise                => Stack(e);
        end;
    end;

###### K10.6.3.2 Trace Info element

<div class="documents-inline-definition-list">

I <sub>RJDHD</sub>  
<div id="rjdhd">

The *Trace Info element* can be used as a point to start decompression of the trace element stream. When the *Trace Info element* is generated there might still be some speculative *P0 elements*. The number of speculative *P0 elements* is indicated by the current speculation depth member of the *Trace Info element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JKLZY</sub>  
<div id="jklzy">

If the analysis of the trace starts with a *Trace Info element* with a nonzero current speculation depth the decompressor must ignore the *Commit element* or *Cancel elements* for these *P0 elements* as they will not have been observed by the decompressor.

</div>

</div>

**K10.6.3.2.1 ProcessTraceInfo()**

    // ProcessTraceInfo()
    // ==================
    // Processes a Trace Info element, resetting the analyzer to a known state.

    func ProcessTraceInfo(e : Element)
    begin
        if ResolutionQueue_Uninitialized() then
            ResolutionQueue_Initialize(e.payload.currentspecdepth);
        end;

        Stack(e);
        return;
    end;

###### K10.6.3.3 Commit element

<div class="documents-inline-definition-list">

R <sub>WGSCJ</sub>  
<div id="wgscj">

The *Commit element* marks a number of *P0 elements* as resolved, and if at the head of the queue pass these elements onto the next stage of the decompressor.

</div>

</div>

**K10.6.3.3.1 ProcessCommit()**

    // ProcessCommit()
    // ===============
    // Processes a Commit element, committing the given number of speculative
    // elements.

    func ProcessCommit(e : Element)
    begin
        var i : integer = 0;

        repeat
            if !ResolutionQueue_Aligned() then
                i = i + 1;
                ResolutionQueue_Align();
            else
                case ResolutionQueue_Front().kind of

                    when {ElementType_Exception, ElementType_Atom, ElementType_Q,
                          ElementType_SourceAddress} =>
                        if !ResolutionQueue_Front().committed then
                            i = i + 1;
                        end;

                        AnalyzeElement(ResolutionQueue_Front());
                        ResolutionQueue_PopFront();

                    otherwise =>
                        AnalyzeElement(ResolutionQueue_Front());
                        ResolutionQueue_PopFront();
                end;
            end;
        until i == e.payload.count;

        return;
    end;

###### K10.6.3.4 Cancel element

<div class="documents-inline-definition-list">

I <sub>NYYFS</sub>  
<div id="nyyfs">

For example, if a *Cancel element* indicates that the three most recent *P0 elements* are canceled, then the trace analyzer must discard:

- The *Cancel element*.

- All elements back to, and including, the third most recent *P0 element*.

- Any *Trace On elements* encountered in that section of the element stream.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SPBCG</sub>  
<div id="spbcg">

When discarding *P0 elements* that have been canceled, a trace analyzer must also discard many other element types that occur in the element stream between the *Cancel element* and the oldest *P0 element* that the *Cancel element* cancels. <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-3-Stage-2--speculation-resolution?lang=en#tbl_mdtbl_canceltypes" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-3-Stage-2--speculation-resolution?lang=en#tbl_mdtbl_canceltypes">Table K10-2</a> shows which elements must be discarded.

<div>

| Element        | Behavior on cancellation |
|----------------|--------------------------|
| Atom           | Remove                   |
| Commit         | Illegal                  |
| Context        | Remove                   |
| Cycle Count    | Process                  |
| Discard        | Illegal                  |
| Exception      | Remove                   |
| Event          | Keep                     |
| Mispredict     | Remove                   |
| Overflow       | Illegal                  |
| Target Address | Remove                   |
| Source Address | Remove                   |
| Timestamp      | Process                  |
| Trace Info     | Keep                     |
| Trace On       | Remove                   |

Table K10-2 Cancel Element Operation

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CBYHC</sub>  
<div id="cbyhc">

When a *Cancel element* occurs, a trace analyzer must not discard *Cycle Count elements*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GZWHY</sub>  
<div id="gzwhy">

When a *Cancel element* occurs, a trace analyzer must not discard *ETEEvents*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZLVXG</sub>  
<div id="zlvxg">

When a *Cancel element* occurs, a trace analyzer must discard *Mispredict elements*.

</div>

</div>

**K10.6.3.4.1 ProcessCancel()**

    // ProcessCancel()
    // ===============
    // Processes a Cancel element, canceling the given number of speculative
    // elements.

    func ProcessCancel(e : Element)
    begin
        var i : integer = 0;

        repeat
            if !ResolutionQueue_Aligned() then
                i = i + 1;
                ResolutionQueue_Align();
            else
                case ResolutionQueue_Back().kind of

                    when {ElementType_Atom, ElementType_Exception, ElementType_Q,
                          ElementType_SourceAddress} =>
                        if !ResolutionQueue_Back().committed then
                            i = i + 1;
                        end;
                    when ElementType_CycleCount, ElementType_Event, ElementType_TraceInfo =>
                        AnalyzeElement(ResolutionQueue_Back());

                    when ElementType_TimeStamp =>
                        AnalyzeElement(ResolutionQueue_Back());
                end;
            end;

            ResolutionQueue_PopBack();
        until i == e.payload.count;

        return;
    end;

###### K10.6.3.5 Discard element

<div class="documents-inline-definition-list">

I <sub>LYPKS</sub>  
<div id="lypks">

A *Discard element* indicates that tracing has become inactive while uncommitted *P0 elements* remain.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YHRPG</sub>  
<div id="yhrpg">

The trace analyzer must cancel all speculative *P0 elements*.

</div>

</div>

**K10.6.3.5.1 ProcessDiscard()**

    // ProcessDiscard()
    // ================
    // Processes a Discard element, discarding all speculative elements.

    func ProcessDiscard(e : Element)
    begin

        while !ResolutionQueue_Aligned() do
                ResolutionQueue_Align();
        end;

        while ResolutionQueue_Length() > 0 do
            case ResolutionQueue_Back().kind of

                when ElementType_Event, ElementType_TraceInfo, ElementType_TimeStamp =>
                    AnalyzeElement(ResolutionQueue_Back());
                    ResolutionQueue_PopBack();

                otherwise => ResolutionQueue_PopBack();
            end;
        end;

        return;
    end;

###### K10.6.3.6 Stack

<div class="documents-inline-definition-list">

I <sub>JTJSW</sub>  
<div id="jtjsw">

The Elements processed by this stage of the decompressor must be stored temporarily until the speculation has been resolved.

</div>

</div>

**K10.6.3.6.1 Stack()**

    // Stack()
    // =======
    // Pushes an element onto the resolution queue.

    func Stack(e : Element)
    begin
        ResolutionQueue_Push(e);
        return;
    end;
