##### ​J1.2.137
AArch64_ReportTagCheckFault

##### J1.2.137 AArch64_ReportTagCheckFault

<div>

    // AArch64_ReportTagCheckFault()
    // =============================
    // Records a Tag Check Fault exception into the appropriate TFSR_ELx.
    func AArch64_ReportTagCheckFault(el : bits(2), ttbr : bit)
    begin
        case el of
            when EL3 =>
                assert ttbr == ‘0’;
                TFSR_EL3().TF0   = ‘1’;
            when EL2 =>
                if ttbr == ‘0’ then
                    TFSR_EL2().TF0   = ‘1’;
                else
                    TFSR_EL2().TF1   = ‘1’;
                end;
            when EL1 =>
                if ttbr == ‘0’ then
                    TFSR_EL1().TF0   = ‘1’;
                else
                    TFSR_EL1().TF1   = ‘1’;
                end;
            when EL0 =>
                if ttbr == ‘0’ then
                    TFSRE0_EL1().TF0 = ‘1’;
                else
                    TFSRE0_EL1().TF1 = ‘1’;
                end;
        end;
    end;

</div>
