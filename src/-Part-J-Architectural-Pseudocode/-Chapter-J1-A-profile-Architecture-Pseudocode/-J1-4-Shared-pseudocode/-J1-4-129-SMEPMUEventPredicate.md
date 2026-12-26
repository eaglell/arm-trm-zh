##### ​J1.4.129 SMEPMUEventPredicate

##### J1.4.129 SMEPMUEventPredicate

<div>

    // SMEPMUEventPredicate()
    // ======================
    // Call the relevant PMU predication events based on the SME instruction properties.
    func SMEPMUEventPredicate{N}(mask1 : bits(N), mask2 : bits(N), esize : integer)
    begin
        PMUEvent(PMU_EVENT_SVE_PRED_SPEC);
        PMUEvent(PMU_EVENT_SME_PRED2_SPEC);
        if AllElementsActive{N}(mask1, esize) && AllElementsActive{N}(mask2, esize) then
            PMUEvent(PMU_EVENT_SME_PRED2_FULL_SPEC);
        else
            PMUEvent(PMU_EVENT_SME_PRED2_NOT_FULL_SPEC);
            if !AnyActiveElement{N}(mask1, esize) && !AnyActiveElement{N}(mask2, esize) then
                PMUEvent(PMU_EVENT_SME_PRED2_EMPTY_SPEC);
            else
                PMUEvent(PMU_EVENT_SME_PRED2_PARTIAL_SPEC);
            end;
        end;
    end;

</div>
