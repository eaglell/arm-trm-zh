##### ​J1.3.43 AArch32_CallHypervisor

##### J1.3.43 AArch32_CallHypervisor

<div>

    // AArch32_CallHypervisor()
    // ========================
    // Performs a HVC call
    noreturn func AArch32_CallHypervisor(immediate : bits(16))
    begin
        assert HaveEL(EL2);
        if !ELUsingAArch32(EL2) then
            AArch64_CallHypervisor(immediate);
        else
            AArch32_TakeHVCException(immediate);
        end;
    end;

</div>
