import { TestBed } from '@angular/core/testing';

import { FitxaketaService } from './fitxaketa.service';

describe('FitxaketaService', () => {
  let service: FitxaketaService;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(FitxaketaService);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
