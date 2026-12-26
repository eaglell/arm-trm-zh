##### ​J1.2.286 InsertIESBBeforeException

##### J1.2.286 InsertIESBBeforeException

<div>

    // InsertIESBBeforeException()
    // ===========================
    // Returns whether an implicit Error synchronization event is inserted before
    // taking an exception, according to the EIESB implementation behavior.
    //
    // If the Effective value of SCTLR_ELx.IESB is 1 when an exception is generated
    // to ELx, any pending Unrecoverable SError exception must be taken before
    // executing any instructions in the exception handler. Depending on the EIESB
    // implementation behavior, this can be before the branch to the exception
    // handler is made.
    func InsertIESBBeforeException(exceptype : Exception, target_el : bits(2)) => boolean
    begin
        // Exclude SError exceptions.
        if exceptype == Exception_SError then
            return FALSE;
        end;
        case GetEIESB() of
            when {EIESB_After_EL3_Conditional,
                  EIESB_None} =>
                // Might insert after taking an exception to EL3, unless the exception is also an SError
                // exception.
                // Or behavior is not described.
                return ImpDefBool(“Has Implicit Error Synchronization Barrier before Exception”);
            when EIESB_Before_EL3_Conditional =>
                // Insert before taking an exception to EL3,
                // unless the exception is also an SError exception.
                if target_el == EL3 && EffectiveEA() == ‘1’ && EffectiveNMEA(EL3) == ‘1’ then
                    return TRUE;
                end;
            when EIESB_Before_All_Conditional =>
                // As EIESB_Before_EL3_Conditional. Also insert before taking exceptions to EL1/EL2
                // when the architectural conditions apply.
                if target_el == EL3 && EffectiveEA() == ‘1’ && EffectiveNMEA(EL3) == ‘1’ then
                    return TRUE;
                elsif target_el IN {EL1, EL2} then
                    if EffectiveNMEA(target_el) == ‘1’ then
                        return TRUE;
                    end;
                end;
            when EIESB_Before_All_NonSError =>
                // Insert before taking all exceptions other than SError exceptions,
                // regardless of the architectural conditions.
                return TRUE;
        end;
        return ImpDefBool(“Has Implicit Error Synchronization Barrier before Exception”);
    end;

</div>
