from django.db import models

# Create your models here.

class ActionAPI(models.Model):
    API = models.CharField(max_length=255, blank=False)
    attackNN = models.CharField(max_length=255, blank=False)
    frr = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    far = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    faceswap = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    dflab = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    fswgan = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    lipsync = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    alae = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)


class SilenceAPI(models.Model):
    NNname = models.CharField(max_length=255, blank=False)
    frr = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    far = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    faceswap = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    dflab = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    fsw_gan = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    lipsync = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    alae = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)