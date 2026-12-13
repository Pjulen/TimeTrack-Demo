import { ComponentFixture, TestBed } from '@angular/core/testing';
import { FitxaketakPage } from './fitxaketak.page';

describe('FitxaketakPage', () => {
  let component: FitxaketakPage;
  let fixture: ComponentFixture<FitxaketakPage>;

  beforeEach(() => {
    fixture = TestBed.createComponent(FitxaketakPage);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
