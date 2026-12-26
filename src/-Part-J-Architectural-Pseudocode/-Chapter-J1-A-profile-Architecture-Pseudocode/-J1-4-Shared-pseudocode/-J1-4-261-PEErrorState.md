##### ​J1.4.261 PEErrorState

##### J1.4.261 PEErrorState

<div>

    // PEErrorState()
    // ==============
    // Returns the error state of the PE on taking an error exception:
    // The PE error state reported to software through the exception syndrome also
    // depends on how the exception is taken, and so might differ from the value
    // returned from this function.
    func PEErrorState(fault : FaultRecord) => ErrorState
    begin
        assert !FaultIsCorrected();
        if (!ErrorIsContained() ||
            (!ErrorIsSynchronized() && !StateIsRecoverable()) ||
             ReportErrorAsUC()) then
            return ErrorState_UC;
        end;
        if !StateIsRecoverable() || ReportErrorAsUEU() then
            return ErrorState_UEU;
        end;
        if ActionRequired() || ReportErrorAsUER() then
            return ErrorState_UER;
        end;
        return ErrorState_UEO;
    end;

</div>
