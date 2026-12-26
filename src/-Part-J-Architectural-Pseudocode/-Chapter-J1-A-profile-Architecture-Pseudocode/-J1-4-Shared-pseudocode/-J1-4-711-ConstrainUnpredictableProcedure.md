##### ​J1.4.711
ConstrainUnpredictableProcedure

##### J1.4.711 ConstrainUnpredictableProcedure

<div>

    // ConstrainUnpredictableProcedure()
    // =================================
    // This is a variant of ConstrainUnpredictable that implements a Constrained
    // Unpredictable behavior for a given Unpredictable situation.
    // The behavior is within permitted behaviors for a given Unpredictable situation,
    // these are documented in the textual part of the architecture specification.
    //
    // This function is expected to be refined in an IMPLEMENTATION DEFINED manner.
    // The details of possible outcomes may not be present in the code and must be interpreted
    // for each use with respect to the CONSTRAINED UNPREDICTABLE specifications
    // for the specific area.
    impdef func ConstrainUnpredictableProcedure(which : Unpredictable)
    begin
        case which of
            when Unpredictable_PMUEVENTCOUNTER =>
                Undefined();
            when Unpredictable_MRC_APSR_TARGET =>
                PSTATE.[N, Z, C, V] = DBGDSCRint()[31:28];
            otherwise =>
                ImpDef(“IMPLEMENTATION_DEFINED”);
        end;
        return;
    end;

</div>
