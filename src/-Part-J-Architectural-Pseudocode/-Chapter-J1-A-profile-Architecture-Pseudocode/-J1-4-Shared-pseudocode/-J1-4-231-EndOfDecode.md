##### ​J1.4.231 EndOfDecode

##### J1.4.231 EndOfDecode

<div>

    // EndOfDecode()
    // =============
    // This function is invoked to end the Decode phase and performs Branch target Checks
    // before taking any UNDEFINED exceptions, NOPs, or continuing to execute.
    func EndOfDecode(reason : DecodeType)
    begin
        if IsFeatureImplemented(FEAT_BTI) && !UsingAArch32() then
            BranchTargetCheck();
        end;
        case reason of
            when Decode_NOP   => ExecuteAsNOP();
            when Decode_UNDEF => Undefined();
            when Decode_OK    => pass;          // Continue to execute.
        end;
        return;
    end;

</div>
