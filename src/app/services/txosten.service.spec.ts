import { TestBed } from '@angular/core/testing';

import { TxostenService } from './txosten.service';

describe('TxostenService', () => {
  let service: TxostenService;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(TxostenService);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
