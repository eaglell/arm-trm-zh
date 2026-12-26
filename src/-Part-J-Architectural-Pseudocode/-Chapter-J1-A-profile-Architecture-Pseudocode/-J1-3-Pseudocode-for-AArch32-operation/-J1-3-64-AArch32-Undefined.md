##### ​J1.3.64 AArch32_Undefined

##### J1.3.64 AArch32_Undefined

<div>

    // AArch32_Undefined()
    // ===================
    noreturn func AArch32_Undefined()
    begin
        if AArch32_GeneralExceptionsToAArch64() then AArch64_Undefined(); end;
        AArch32_TakeUndefInstrException();
    end;

</div>
