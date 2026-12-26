##### ​J1.2.263 SetCurrentGCSPointer

##### J1.2.263 SetCurrentGCSPointer

<div>

    // SetCurrentGCSPointer()
    // ======================
    // Writes a value to the current GCS pointer register.
    func SetCurrentGCSPointer(ptr : bits(64))
    begin
        case PSTATE.EL of
            when EL0 =>
                GCSPR_EL0().PTR = ptr[63:3];
            when EL1 =>
                GCSPR_EL1().PTR = ptr[63:3];
            when EL2 =>
                GCSPR_EL2().PTR = ptr[63:3];
            when EL3 =>
                GCSPR_EL3().PTR = ptr[63:3];
        end;
        return;
    end;

</div>
