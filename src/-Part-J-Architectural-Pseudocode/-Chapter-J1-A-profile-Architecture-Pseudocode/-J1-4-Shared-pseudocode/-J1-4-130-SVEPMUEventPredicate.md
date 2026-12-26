##### ​J1.4.130 SVEPMUEventPredicate

##### J1.4.130 SVEPMUEventPredicate

<div>

    // SVEPMUEventPredicate()
    // ======================
    // Call the relevant PMU predication events based on the SVE instruction properties.
    func SVEPMUEventPredicate{N}(mask : bits(N), esize : integer)
    begin
        PMUEvent(PMU_EVENT_SVE_PRED_SPEC);
        if AllElementsActive{N}(mask, esize) then
            PMUEvent(PMU_EVENT_SVE_PRED_FULL_SPEC);
        else
            PMUEvent(PMU_EVENT_SVE_PRED_NOT_FULL_SPEC);
            if !AnyActiveElement{N}(mask, esize) then
                PMUEvent(PMU_EVENT_SVE_PRED_EMPTY_SPEC);
            else
                PMUEvent(PMU_EVENT_SVE_PRED_PARTIAL_SPEC);
            end;
        end;
    end;

</div>
