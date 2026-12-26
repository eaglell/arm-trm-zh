##### ​J1.4.356 FPProcessException

##### J1.4.356 FPProcessException

<div>

    // FPProcessException()
    // ====================
    //
    // The ‘fpcr’ argument supplies FPCR control bits. Status information is
    // updated directly in the FPSR where appropriate.
    func FPProcessException(except : FPExc, fpcr : FPCR_Type)
    begin
        var cumul : integer;
        // Determine the cumulative exception bit number
        case except of
            when FPExc_InvalidOp    => cumul = 0;
            when FPExc_DivideByZero => cumul = 1;
            when FPExc_Overflow     => cumul = 2;
            when FPExc_Underflow    => cumul = 3;
            when FPExc_Inexact      => cumul = 4;
            when FPExc_InputDenorm  => cumul = 7;
        end;
        // When FEAT_TRAPFPE is implemented, the control bits FPCR.{IDE, IXE, UFE, OFE, DZE, IOE}
        // can be independently set to 1.
        // Otherwise when FEAT_TRAPFPE is not implemented, bits FPCR.{IDE, IXE, UFE, OFE, DZE, IOE}
        // are RAZ/WI.
        let enable : integer = cumul + 8;
        if (fpcr[enable] == ‘1’ && (!IsFeatureImplemented(FEAT_SME) || PSTATE.SM == ‘0’ ||
              IsFullA64Enabled())) then
            // Trapping of the exception enabled.
            // It is IMPLEMENTATION DEFINED how exceptions and in what order that they may be
            // accumulated before calling FPTrappedException().
            var accumulated_exceptions : bits(8) = GetAccumulatedFPExceptions();
            accumulated_exceptions[cumul] = ‘1’;
            if !ImpDefBool(“Accumulate floating-point exceptions before trapping”) then
                if UsingAArch32() then
                    AArch32_FPTrappedException(accumulated_exceptions);
                else
                    let is_ase : boolean = IsASEInstruction();
                    AArch64_FPTrappedException(is_ase, accumulated_exceptions);
                end;
            else
                // The exceptions generated by this instruction are accumulated by the PE and
                // FPTrappedException is called later during its execution, before the next
                // instruction is executed. This field is cleared at the start of each FP instruction.
                SetAccumulatedFPExceptions(accumulated_exceptions);
            end;
        elsif UsingAArch32() then
            // Set the cumulative exception bit
            FPSCR()[cumul] = ‘1’;
        else
            // Set the cumulative exception bit
            FPSR()[cumul] = ‘1’;
        end;
        return;
    end;

</div>
