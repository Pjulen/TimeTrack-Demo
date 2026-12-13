import { ComponentFixture, TestBed } from '@angular/core/testing';
import { TxostenakPage } from './txostenak.page';

describe('TxostenakPage', () => {
  let component: TxostenakPage;
  let fixture: ComponentFixture<TxostenakPage>;

  beforeEach(() => {
    fixture = TestBed.createComponent(TxostenakPage);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
